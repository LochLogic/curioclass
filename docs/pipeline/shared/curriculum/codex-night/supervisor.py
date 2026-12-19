r"""Curio Class read supervisor (2026-12-02, owner-approved). Run every 10 minutes by the scheduled task
CurioSupervisor, from S:\CurioClass:  python -X utf8 _scratch\codex-night\supervisor.py

Rule (Lemay, 2026-12-02): progression work always comes first. When progression lines are open (reads or re-reads
not done, not held, not claimed by a live reader), the progression pool runs and the authoring lanes are told to stop
after their current job. When no progression line is open, the lanes draft where nothing exists yet (math and ELA
section plans, in their own clones); they come back off as soon as a progression line opens. Arts and Music is never
touched (Gemini's). The other read pool (plan reads and triage) is left as it is.
Writes only: lane STOP files, _scratch\codex-night\supervisor.log. Starts scheduled tasks; never runs git.
"""
import datetime as dt
import subprocess
import time
from pathlib import Path

ROOT = Path.cwd()
HERE = ROOT / '_scratch' / 'codex-night'
STALE = 4 * 3600
LANES = {   # task name: (clone, STOP file inside it)
    'CurioLane-math': (Path(r'S:\CurioClass-write-math'), Path('build/sections/math/STOP')),
    'CurioLane-ela': (Path(r'S:\CurioClass-write-ela'), Path('build/sections/ela/STOP')),
}


def log(s):
    with open(HERE / 'supervisor.log', 'a', encoding='utf-8') as f:
        f.write('%s %s\n' % (dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), s))


def held():
    f = HERE / 'hold.txt'
    if not f.exists():
        return set()
    return {t for ln in f.read_text(encoding='utf-8-sig').splitlines() for t in ln.split('#')[0].split()}


def open_progression_lines():
    f = HERE / 'progression-reads.txt'
    rows = [ln for ln in f.read_text(encoding='utf-8-sig').splitlines() if ln.strip() and not ln.lstrip().startswith('#')]
    h, out = held(), []
    for i, _ in enumerate(rows, 1):
        t = 'v%d' % i
        if t in h or (HERE / 'done' / t).exists():
            continue
        c = HERE / 'claims' / t
        if c.exists() and time.time() - c.stat().st_mtime <= STALE:
            continue                                   # a live reader holds it
        out.append(t)
    return out


def task_running(name):
    p = subprocess.run(['schtasks', '/Query', '/TN', name, '/FO', 'LIST', '/V'], capture_output=True, text=True)
    return p.returncode == 0 and any(ln.split(':', 1)[-1].strip() == 'Running'
                                     for ln in p.stdout.splitlines() if ln.strip().startswith('Status'))


def run_task(name):
    p = subprocess.run(['schtasks', '/Run', '/TN', name], capture_output=True, text=True)
    log('start %s: %s' % (name, (p.stdout or p.stderr).strip()[:200]))


def main():
    opened = open_progression_lines()
    if opened:
        if not task_running('CurioReads-prog'):
            run_task('CurioReads-prog')
        for name, (clone, stop) in LANES.items():
            s = clone / stop
            if clone.exists() and not s.exists():
                s.parent.mkdir(parents=True, exist_ok=True)
                s.write_text('supervisor: progression lines open (%s)\n' % ' '.join(opened[:10]), encoding='utf-8')
                log('%s: STOP (progression open: %d lines)' % (name, len(opened)))
    else:
        for name, (clone, stop) in LANES.items():
            if not clone.exists():
                continue
            s = clone / stop
            if s.exists() and s.read_text(encoding='utf-8', errors='replace').startswith('supervisor:'):
                s.unlink()                             # only a STOP this script wrote; a person's STOP stays
                log('%s: STOP removed (no progression line open)' % name)
            if not s.exists() and not task_running(name):
                run_task(name)


if __name__ == '__main__':
    try:
        main()
    except Exception as e:  # keep the task quiet; the log says what broke
        log('error: %r' % e)
