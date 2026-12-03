r"""Bring the PC checkout (S:\CurioClass) up to origin/main before any Codex pool starts (2026-12-03, Lemay).

Run from S:\CurioClass:  python -X utf8 _scratch\codex-night\pc_sync.py [--install]
Every run-*.cmd pool wrapper calls it first and starts its pool only when it exits 0. night_reads.py's own start-up
sync (no --no-sync) calls sync() below too.

What it does, in order (log: _scratch\codex-night\sync.log):
1. Takes _scratch\codex-night\sync.lock, so two pools starting together never run git at once.
2. If a pool is already reading the checkout (a live claim: a claims\ folder younger than 4 hours with no done mark),
   it does not touch the files under that pool. It starts only if the checkout already matches origin/main.
3. Refuses if the checkout is not on main, or if main has commits that origin/main lacks (never drops a commit).
4. Sets aside local edits: generated files (GENERATED below) are reset to HEAD, since every build remakes them; any
   other edit, untracked files included, goes to `git stash push -u -m "pc-sync <time>"` (`git stash list` shows them,
   `git stash pop` brings one back). _scratch\ is ignored by git, so the pools' own files are never stashed.
5. Fast-forwards main to origin/main. If anything fails it exits 1 and the pool does not start on old text.
6. Copies the runner scripts (scripts\codex-night\*.py) from the synced checkout into _scratch\codex-night\, so the
   pools run the code on main. With --install it also copies the run-*.cmd wrappers (only while no pool is running:
   cmd.exe reads a batch file line by line, so a wrapper is never overwritten from inside a run).

First run on a PC whose _scratch copy predates this script (one line, from S:\CurioClass):
    git fetch origin main && git show origin/main:scripts/codex-night/pc_sync.py > _scratch\codex-night\pc_sync.py && python -X utf8 _scratch\codex-night\pc_sync.py --install
"""
import argparse
import datetime as dt
import os
import shutil
import subprocess
import sys
import re
import time
from pathlib import Path

ROOT = Path.cwd()
HERE = ROOT / '_scratch' / 'codex-night'
LOCK = HERE / 'sync.lock'
STALE = 4 * 3600                      # same as the runners' claim timeout
LOCK_WAIT, LOCK_STALE = 300, 900      # seconds
GENERATED = ('docs/COURSES-STATUS.md', 'docs/BUILD-BOARD.md', 'docs/TOOL-BINS.md')
SRC = Path('scripts') / 'codex-night'


def log(s):
    HERE.mkdir(parents=True, exist_ok=True)
    line = '%s sync: %s' % (dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), s)
    print(line)
    with open(HERE / 'sync.log', 'a', encoding='utf-8') as f:
        f.write(line + '\n')


def git(*args):
    return subprocess.run(['git', '-C', str(ROOT)] + list(args), capture_output=True, text=True,
                          encoding='utf-8', errors='replace')


def out(p):
    return ((p.stderr or '') + (p.stdout or '')).strip()[-400:]


def live_claims():
    claims, done = HERE / 'claims', HERE / 'done'
    if not claims.is_dir():
        return []
    now, live = time.time(), []
    for c in claims.iterdir():
        # fix lines (x<n>) work in their own worktrees, never in this checkout, so they do not hold a sync back
        if not c.is_dir() or '.stale-' in c.name or (done / c.name).exists() or re.fullmatch(r'x\d+', c.name):
            continue
        try:
            if now - c.stat().st_mtime < STALE:
                live.append(c.name)
        except OSError:
            pass
    return live


def take_lock():
    t0 = time.time()
    while True:
        try:
            os.close(os.open(str(LOCK), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            return True
        except FileExistsError:
            try:
                if time.time() - LOCK.stat().st_mtime > LOCK_STALE:
                    LOCK.unlink()
                    log('removed a stale sync.lock')
                    continue
            except OSError:
                continue
            if time.time() - t0 > LOCK_WAIT:
                log('sync.lock held for %d seconds; not starting' % LOCK_WAIT)
                return False
            time.sleep(5)


def set_aside():
    """Reset generated files, stash everything else. True when the tree is clean afterwards."""
    st = git('status', '--porcelain', '--untracked-files=all')
    if st.returncode:
        log('git status failed: %s' % out(st))
        return False
    paths = [ln[3:].strip().strip('"') for ln in st.stdout.splitlines() if ln.strip()]
    if not paths:
        return True
    gen = [p for p in paths if p.replace('\\', '/') in GENERATED]
    if gen:
        r = git('checkout', 'HEAD', '--', *gen)
        if r.returncode:
            log('could not reset generated files %s: %s' % (gen, out(r)))
            return False
        log('reset generated file(s) to HEAD: %s' % ', '.join(gen))
    rest = [p for p in paths if p not in gen]
    if rest:
        msg = 'pc-sync %s' % dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        r = git('stash', 'push', '-u', '-m', msg)
        if r.returncode:
            log('git stash failed: %s' % out(r))
            return False
        log('stashed %d local edit(s) as "%s" (git stash list; git stash pop to restore): %s'
            % (len(rest), msg, ', '.join(rest[:12]) + (' ...' if len(rest) > 12 else '')))
    if git('status', '--porcelain', '--untracked-files=all').stdout.strip():
        log('checkout still not clean after setting edits aside; not starting')
        return False
    return True


def copy_runners(install):
    src = ROOT / SRC
    if not src.is_dir():
        log('no %s in the checkout; runner copies left as they are' % SRC)
        return
    changed = []
    for f in sorted(src.iterdir()):
        if f.suffix == '.py' or (install and f.suffix == '.cmd'):
            dst = HERE / f.name
            if not dst.exists() or dst.read_bytes() != f.read_bytes():
                shutil.copyfile(f, dst)
                changed.append(f.name)
    log('runner copies updated: %s' % (', '.join(changed) if changed else 'none changed'))


def sync(install=False):
    """True when the checkout is on main at origin/main and the pool may start."""
    HERE.mkdir(parents=True, exist_ok=True)
    if not take_lock():
        return False
    try:
        br = git('rev-parse', '--abbrev-ref', 'HEAD').stdout.strip()
        if br != 'main':
            log('checkout is on %r, not main; not starting' % br)
            return False
        f = git('fetch', 'origin', 'main')
        if f.returncode:
            log('git fetch failed; not starting. %s' % out(f))
            return False
        head = git('rev-parse', 'HEAD').stdout.strip()
        tip = git('rev-parse', 'origin/main').stdout.strip()
        live = live_claims()
        if live:
            if head == tip:
                log('a pool is running (%s); checkout already at origin/main %s, starting' % (', '.join(live[:6]), tip[:8]))
                return True
            log('a pool is running (%s) on %s, behind origin/main %s; not syncing under it and not starting. '
                'Start this pool once that one ends.' % (', '.join(live[:6]), head[:8], tip[:8]))
            return False
        ahead = git('rev-list', '--count', 'origin/main..HEAD').stdout.strip()
        if ahead not in ('', '0'):
            log('main has %s commit(s) not on origin/main; not starting (push or move them first)' % ahead)
            return False
        if not set_aside():
            return False
        m = git('merge', '--ff-only', 'origin/main')
        if m.returncode:
            log('main cannot fast-forward to origin/main; not starting. %s' % out(m))
            return False
        log('main %s' % ('already at %s' % tip[:8] if head == tip else '%s -> %s' % (head[:8], tip[:8])))
        copy_runners(install)
        return True
    finally:
        try:
            LOCK.unlink()
        except OSError:
            pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--install', action='store_true', help='also copy the run-*.cmd wrappers (no pool running)')
    a = ap.parse_args()
    if a.install and live_claims():
        log('--install refused: a pool is running')
        return 1
    return 0 if sync(a.install) else 1


if __name__ == '__main__':
    sys.exit(main())
