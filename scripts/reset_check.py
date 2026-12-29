"""Facts for docs/RESET-CHECKLIST.md: what is unsaved, unpublished, stale or ready to clear. Reads only, changes nothing.

    python -X utf8 scripts/reset_check.py            under a minute: this folder, pull requests, branches, records, lanes, disk
    python -X utf8 scripts/reset_check.py --trees    also every worktree (about 10 minutes for 400): unsaved files, commits
                                                     not in main or this branch, files git ignores

Run it from the lead's worktree. "Ready to clear" is a list to look at, never an order to delete.
"""
import csv, datetime as dt, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = 'LochLogic/curioclass'
KEEP = re.compile(r'^(main|lane/.*|hold/.*|gemini/.*)$')          # never offered for clearing
BASE = ['origin/main', 'HEAD']


def run(*a, cwd=ROOT):
    r = subprocess.run(a, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.returncode, r.stdout.strip()


def git(*a, cwd=ROOT):
    return run('git', '--no-optional-locks', *a, cwd=cwd)[1]


def head(t):
    print('\n== ' + t)


def age(day):
    return (dt.date.today() - dt.date.fromisoformat(day)).days


def here():
    head('This folder')
    s = git('status', '--short').splitlines()
    print(f"branch {git('branch', '--show-current')}; {len(s)} unsaved file(s); "
          f"{git('rev-list', '--count', '--no-merges', 'origin/main..HEAD')} commit(s) not on main; "
          f"{git('rev-list', '--count', 'HEAD..origin/main')} commit(s) on main not here")
    main = git('worktree', 'list', '--porcelain').splitlines()[0][9:]
    print(f"main checkout {main}: {git('rev-list', '--count', 'HEAD..origin/main', cwd=main)} commit(s) behind, "
          f"{len(git('status', '--short', cwd=main).splitlines())} unsaved file(s)")
    d = shutil.disk_usage(ROOT)
    print(f'disk: {d.free / 2**30:.0f} GB free of {d.total / 2**30:.0f}' + ('  LOW' if d.free / d.total < .1 else ''))


def pulls():
    head('Open pull requests')
    code, out = run('gh', 'pr', 'list', '--repo', REPO, '--state', 'open', '--limit', '100', '--json',
                    'number,title,headRefName,createdAt', '--jq',
                    '.[]|"\\(.number) \\(.createdAt[:10]) \\(.headRefName): \\(.title)"')
    print('cannot read pull requests (gh failed)' if code else out or 'none')


def refs(where, merged):
    fmt = '%(refname:short)|%(committerdate:short)'
    got = [x.split('|') for x in git('for-each-ref', where, f'--{merged}', 'origin/main', f'--format={fmt}').splitlines()]
    out = []
    for n, d in got:
        n = n.removeprefix('origin/') if 'remotes' in where else n
        if n not in ('origin', 'HEAD') and not KEEP.match(n):
            out.append((n, d))
    return out


def branches():
    head('Branches')
    for name, where in (('GitHub', 'refs/remotes/origin'), ('this PC', 'refs/heads')):
        m, u = refs(where, 'merged'), refs(where, 'no-merged')
        print(f'{name}: {len(m)} fully in main (ready to clear), {len(u)} not (lanes and holds left out)')
        ref = 'origin/' if 'remotes' in where else ''
        for n, d in u:
            own = git('rev-list', '--count', '--no-merges', ref + n, '--not', *BASE)
            if own != '0':
                print(f'   look at {n} ({d}): {own} commit(s) that are nowhere else here')


def records():
    head('Records')
    for f, pat in (('docs/HANDOFF.md', r'as of (\d{4}-\d\d-\d\d)'), ('docs/ROADMAP.md', r'Where it stands \((\d{4}-\d\d-\d\d)')):
        m = re.search(pat, open(os.path.join(ROOT, f), encoding='utf-8').read())
        print(f'{f}: ' + (f'dated {m[1]}, {age(m[1])} day(s) old' if m else 'NO DATE FOUND'))
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'data/plans/later.csv'), encoding='utf-8-sig')))
    n = [r for r in rows if r['state'] != 'done']
    print(f'data/plans/later.csv: {len(n)} open of {len(rows)}')
    log = open(os.path.join(ROOT, 'docs/agents/decisions/DESK-ANSWERS.md'), encoding='utf-8').read()
    print('decision log: newest date in it ' + max(re.findall(r'20\d\d-\d\d-\d\d', log), default='none'))


def lanes():
    base = os.path.join(git('worktree', 'list', '--porcelain').splitlines()[0][9:], '_work', 'lanes')
    if not os.path.isdir(base):
        return
    head('Lanes (last log line)')
    for d in sorted(x for x in os.listdir(base) if x.startswith('sd-')):
        b = os.path.join(base, d, 'build', 'lanes')
        for s in sorted(os.listdir(b)) if os.path.isdir(b) else []:
            f = os.path.join(b, s, 'run.log')
            if os.path.isfile(f):
                last = (open(f, encoding='utf-8', errors='replace').read().strip().splitlines() or [''])[-1]
                flag = ' [STOP]' if os.path.exists(os.path.join(b, s, 'STOP')) else ''
                print(f'{d[3:]:20}{flag} {last[:120]}')


def tree(p):
    if not os.path.isdir(p):
        return p, 'missing', '', '', ''
    s = git('status', '--short', '--ignored=matching', cwd=p).splitlines()
    ig = [x[3:] for x in s if x.startswith('!!') and '__pycache__' not in x]
    own = git('rev-list', '--count', git('rev-parse', 'HEAD', cwd=p), '--not', *BASE)
    return p, str(sum(not x.startswith('!!') for x in s)), own, git('log', '-1', '--format=%cs', cwd=p), ' '.join(ig)


def trees():
    head('Worktrees')
    ps = [x[9:] for x in git('worktree', 'list', '--porcelain').splitlines() if x.startswith('worktree ')]
    with ThreadPoolExecutor(3) as ex:                              # three at a time: the disk is the limit
        got = list(ex.map(tree, ps))
    ok = [x for x in got if x[1:3] == ('0', '0')]
    print(f'{len(got)} in all; {len(ok)} saved and fully in main or this branch (ready to clear once the ignored files are looked at)')
    print('path | unsaved | own commits | last commit | ignored files')
    for x in got:
        print(' | '.join(x))


if __name__ == '__main__':
    git('fetch', '-q', 'origin')
    for f in (here, pulls, branches, records, lanes):
        f()
    if '--trees' in sys.argv:
        trees()
