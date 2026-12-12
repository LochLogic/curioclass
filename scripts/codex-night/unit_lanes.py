r"""Codex unit-plan lanes for the chain subjects: write, contributor-read and fix unit plans, one lane per family.

    python -X utf8 scripts/codex-night/unit_lanes.py run <lane> [--courses N]   run one lane (from its own worktree)
    python -X utf8 scripts/codex-night/unit_lanes.py ladders                    the lanes and their courses in order
    python -X utf8 scripts/codex-night/unit_lanes.py status [<lane>]            per lane: course, units ready, last log line
    python -X utf8 scripts/codex-night/unit_lanes.py --self-test

Lemay, 2026-12-10: Codex powers through every unwritten unit plan whose layers above are green, serially by grade
within a family and in parallel across families; Arts and Music stay Gemini's. A lane climbs its LADDER from the
lowest grade (AGENTS.md "Serially up through the grades"). For each course it takes the units the chain shows `open`
in order, two at a time: a write job (`kit.py brief unit write`), then a fresh Codex session reads them
(`kit.py brief unit read`), fixes FIRM in the unit plan and files the read with `stamp.py accept` (never --final).
A unit whose read does not pass is read again by a fresh session, at most three reads; after that it is left for the
lead and the lane goes on. The next course starts only when the course below has every unit `ready` (contributor
read passed) or left for the lead, and only while --courses allows (default 1: the lowest open course only, so
Claude's final reads and kit lessons land before the next grade).

Codex jobs never run git. The runner commits only the course's own paths and stamps.csv after each job, merges
origin/main in and pushes lane/units-<lane>, then keeps one pull request open with auto-merge on (codex_lane.auto_pr).
Run each lane from its own git worktree (S:\CurioClass\_work\lanes\<lane>) so lanes never share a working tree.

State (git-ignored): _scratch/unit-lanes/<lane>/ in the worktree: run.log, usage.csv, jobs/. Stop gently with a STOP
file in that folder, or STOP in the shared folder named by --stop-dir (default the worktree's _scratch/unit-lanes/).
A usage limit pauses the lane 30 minutes and the same job runs again. Soft stop: no job starts while the tightest
Codex window has 2 percent or less left (codex_left, from ~/.codex/sessions); the lane waits until it refills.
"""
import argparse
import csv
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import codex_lane as cl   # noqa: E402  (codex_exe, rooted, auto_pr, models, limits)

PY = sys.executable
BATCH = 2
MAX_READS = 3
STALL, TIMEBOX, LIMIT_PAUSE = cl.STALL, cl.TIMEBOX, cl.LIMIT_PAUSE
# Soft stop (Lemay, 2026-12-10: "we can use it all", but stop softly in the last 1 or 2 percent): no new job starts
# while the tightest Codex window has SOFT_FLOOR percent or less left; the lane waits and goes on once it refills.
SOFT_FLOOR = cl.SOFT_FLOOR   # Lemay Dec 11: run the pool down to 1%
SESSIONS = Path.home() / '.codex' / 'sessions'

# Lanes: one per family (AGENTS.md "Serially up through the grades": a subject, health or PE). Arts and Music are
# Gemini's; personal finance is folded into economics; world languages are shelved.
LANE_PREFIX = {
    'library': 'library-and-research-skills-',
    'health': 'health-grades-',
    'pe': 'physical-education-grades-',
    'cs': 'computer-science-',
    'cte': ('career-exploration-', 'career-pathways-'),
    'sel': 'social-and-emotional-learning-',
    'eld': 'english-language-development-',
    # Lemay 2026-12-12: the core electives with no unit plans yet, one lane each (kit.py renders the core write brief)
    'precalc': ('precalculus',),
    'calc': ('calculus',),
    'stats': ('statistics',),
    'ess': ('earth-and-space-science',),
    'envsci': ('environmental-science',),
    'psych': ('psychology',),
}
GRADE_ORDER = ['K', 'k-2', '1', '2', '3', '3-5', '4', '5', '6', '6-8', '7', '8', '9', '9-12', '10', '11', '12']

# The runner note is read from this file before every job, so a change merged to main reaches running lanes at their
# next job (each lane merges origin/main in after every commit) without a restart.
NOTE_FILE = ROOT / 'scripts' / 'codex-night' / 'unit-lanes-note.md'
READ_NOTE = " File each report with `--reader \"Codex (contributor read)\"`."
# Lemay 2026-12-12: the writer never reads its own unit. In a lane, "File your read" is skipped and every unit goes to
# a separate read job, so each unit gets an independent contributor read before Claude's final read.
WRITE_NOTE = ("\n\nNote from the runner: skip the brief's \"File your read\" section. Do not read your own units as a "
              "reader, do not write a read report and never run `stamp.py accept`: a separate reader reads every unit "
              "you write. Run `unitplan.py check` until it passes, then commit as the brief says, without a read "
              "report or stamp.")


def ladders():
    rows = list(csv.DictReader(open(ROOT / 'data' / 'plans' / 'course-list.csv', encoding='utf-8')))
    out = {}
    for lane, pre in LANE_PREFIX.items():
        cs = [r for r in rows if r['id'].startswith(pre) and r.get('status', 'active') == 'active']
        out[lane] = [r['id'] for r in sorted(cs, key=lambda r: GRADE_ORDER.index(r['grade'])
                                             if r['grade'] in GRADE_ORDER else 99)]
    return out


def now():
    return dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')


def run(args, timeout=1800):
    try:
        r = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace',
                           timeout=timeout)
        return r.returncode, (r.stdout or '') + (r.stderr or '')
    except subprocess.TimeoutExpired:
        return 1, 'timed out'


def unit_states(course):
    """{unit number: chain state} for the course's unit nodes that are open or ready (green ones are not listed)."""
    code, out = run([PY, '-X', 'utf8', 'scripts/chain.py', 'status', course], timeout=600)
    states, layer = {}, ''
    for ln in out.splitlines():
        m = re.match(r'  (\S.*?)\s{2,}(\w+)\s+\d+ of \d+ green', ln)
        if m:
            layer = m.group(1)
            continue
        m = re.match(r'\s+unit:%s:(\d+)\s+(\w+)' % re.escape(course), ln)
        if m:
            states[int(m.group(1))] = m.group(2)
    nc = nonchain_states(course, out) if re.search(r'^  Unit plans\s+blocked', out, re.M) else None
    if nc:      # a core elective outside chain.ON: the stamp states stand in for the chain's (Lemay 2026-12-12)
        states = nc[1]
        out = '  Scope and sequence   %s    %d of 1 green (stamp state, outside chain.ON)\n' % (nc[0], nc[0] == 'green') + out
    return states, out


NONCHAIN_PROBE = ("import sys, json; sys.path.insert(0, 'scripts'); import chain, stamp; c, n = sys.argv[1], int(sys.argv[2]); "
                  "print(json.dumps({'chain': chain.is_chain(c), 'ss': stamp.state('ss:' + c), "
                  "'units': {u: stamp.state('unit:%s:%d' % (c, u)) for u in range(1, n + 1)}}))")


def nonchain_states(course, out):
    """For a course outside chain.ON (the core electives), chain.py shows every layer "blocked" because no anchors are
    written there. The unit layer is open when the scope's latest stamp is a passing read of its current text (held);
    a unit with a held stamp counts as ready, any other as open. None for a chain course."""
    _, _, total = layer_line(out, 'Unit plans')
    code, res = run([PY, '-X', 'utf8', '-c', NONCHAIN_PROBE, course, str(total)], timeout=300)
    try:
        d = json.loads(res.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return None
    if d['chain']:
        return None
    return ('green' if d['ss'] == 'held' else d['ss'],
            {int(u): ('ready' if s == 'held' else 'open') for u, s in d['units'].items()})


def layer_line(out, title):
    m = re.search(r'^  %s\s+(\w+)\s+(\d+) of (\d+) green' % re.escape(title), out, re.M)
    return (m.group(1), int(m.group(2)), int(m.group(3))) if m else (None, 0, 0)


def owner(p):
    """The account name that owns a file or folder ('' when unknown or not on Windows)."""
    if os.name != 'nt':
        return ''
    import ctypes
    from ctypes import wintypes
    adv = ctypes.WinDLL('advapi32', use_last_error=True)
    sid, sd = ctypes.c_void_p(), ctypes.c_void_p()
    # GetNamedSecurityInfoW(path, SE_FILE_OBJECT=1, OWNER_SECURITY_INFORMATION=1, &owner, 0, 0, 0, &descriptor)
    if adv.GetNamedSecurityInfoW(str(p), 1, 1, ctypes.byref(sid), None, None, None, ctypes.byref(sd)):
        return ''
    try:
        name, dom = ctypes.create_unicode_buffer(256), ctypes.create_unicode_buffer(256)
        n1, n2, use = wintypes.DWORD(256), wintypes.DWORD(256), wintypes.DWORD()
        if not adv.LookupAccountSidW(None, sid, name, ctypes.byref(n1), dom, ctypes.byref(n2), ctypes.byref(use)):
            return ''
        return name.value
    finally:
        ctypes.windll.kernel32.LocalFree(sd)


def sandbox_made(p):
    return owner(p).lower().startswith('codexsandbox')


def reown(p, force=False):
    """Re-create one sandbox-made file under the runner's own account (1 when it did); see Lane.reset_acls."""
    try:
        if not p.is_file() or not (force or sandbox_made(p)):
            return 0
        data = p.read_bytes()
        p.unlink()
        p.write_bytes(data)
        return 1
    except OSError:
        return 0


def reown_tree(top, force=False):
    """Re-create a sandbox-made folder (a new one of the runner's, its entries moved in) and every sandbox-made folder
    and file below it; the count re-created."""
    if not top.exists():
        return 0
    if top.is_file():
        return reown(top, force)
    n = 0
    if force or sandbox_made(top):
        old = top.with_name(top.name + '.sandbox-old')
        try:
            top.rename(old)
            top.mkdir()
            for e in old.iterdir():
                e.rename(top / e.name)
            old.rmdir()
            n += 1
        except OSError:
            if old.exists() and not top.exists():
                old.rename(top)
            return n
    for e in list(top.iterdir()):
        n += reown_tree(e, force) if e.is_dir() else reown(e, force)
    return n


def codex_left():
    """(percent left in the tightest Codex rate-limit window, its resets_at or None), from the newest rate_limits any
    Codex session logged (every session, the lanes' and the app's, shares one budget); (None, None) when none says."""
    days = sorted((d for d in SESSIONS.glob('*/*/*') if d.is_dir()), reverse=True)[:3]
    files = sorted((f for d in days for f in d.glob('rollout-*.jsonl')), key=lambda f: f.stat().st_mtime, reverse=True)
    for f in files[:8]:
        try:
            with open(f, 'rb') as h:
                h.seek(max(0, f.stat().st_size - 4_000_000))
                tail = h.read().decode('utf-8', 'replace')
        except OSError:
            continue
        i = tail.rfind('"rate_limits":')
        if i < 0:
            continue
        try:
            rl, _ = json.JSONDecoder().raw_decode(tail[i + len('"rate_limits":'):].lstrip())
        except ValueError:
            continue
        if not isinstance(rl, dict):
            continue    # "rate_limits": null
        wins = [w for w in (rl.get('primary'), rl.get('secondary')) if isinstance(w, dict) and 'used_percent' in w]
        # A window whose resets_at has passed has refilled: the newest log may predate the reset when every lane is
        # waiting and no session has run since, so reading it as still spent would keep the lanes waiting forever.
        fresh = [w for w in wins if not (w.get('resets_at') and float(w['resets_at']) < time.time())]
        if wins and not fresh:
            return 100.0, None
        wins = fresh
        if wins:
            w = max(wins, key=lambda w: float(w['used_percent']))
            return round(100 - float(w['used_percent']), 1), w.get('resets_at')
    return None, None


def written(course, n):
    p = ROOT / 'docs' / 'courses' / course / ('s%02d.md' % n)
    return p.exists() and 'TODO(writer)' not in p.read_text(encoding='utf-8', errors='replace')


class Lane:
    def __init__(self, lane, stop_dir=None):
        self.lane = lane
        self.dir = ROOT / '_scratch' / 'unit-lanes' / lane
        (self.dir / 'jobs').mkdir(parents=True, exist_ok=True)
        self.stop_dir = Path(stop_dir) if stop_dir else ROOT / '_scratch' / 'unit-lanes'
        self.branch = 'lane/units-' + lane

    def log(self, line):
        line = '%s %s' % (now(), line)
        print(line, flush=True)
        with open(self.dir / 'run.log', 'a', encoding='utf-8') as f:
            f.write(line + '\n')

    def stopped(self):
        return (self.dir / 'STOP').exists() or (self.stop_dir / 'STOP').exists()

    # ---------------------------------------------------------------- git (the runner's hands, never the job's)
    def commit(self, course, msg):
        allowed = ('docs/courses/%s/' % course, 'data/plans/%s/' % course, 'docs/reviews/%s/' % course)
        with cl.gitlock():
            paths = [p for p, _ in cl.porcelain() if p.startswith(allowed) or p == 'data/plans/stamps.csv'
                     or (p.startswith('data/plans/stamps.d/') and p.endswith('.csv'))]
            other = [p for p, _ in cl.porcelain() if p not in paths and not p.startswith(('build/', '_scratch/'))]
            if other:
                self.log('note: files outside %s changed (not committed): %s' % (course, ', '.join(other[:12])))
            if not paths:
                return ''
            cl.git('add', '-A', '--', *paths)
            code, out = cl.git('commit', '-q', '-m', 'Codex unit lane (%s): %s\n\nRun by scripts/codex-night/'
                               'unit_lanes.py; contributor work, Claude final reads follow.' % (self.lane, msg),
                               '--', *paths)
            if code:
                self.log('commit failed: %s' % out.strip()[:300])
                return ''
            self.push()
            return cl.git('rev-parse', '--short', 'HEAD')[1].strip()

    def push(self):
        code, out = cl.git('pull', '-q', '--no-rebase', '--no-edit', 'origin', 'main')
        if code:
            cl.git('merge', '--abort')
            self.log('pull of main held (a conflict; the lead merges by hand): %s' % out.strip()[:200])
        code, out = cl.git('push', '-q', 'origin', 'HEAD:refs/heads/' + self.branch)
        if code:
            self.log('push held (the commit stays local; the next push carries it): %s' % out.strip()[:200])
        else:
            cl.auto_pr(self.log, self.branch)

    # ---------------------------------------------------------------- one Codex job
    def codex(self, name, prompt, model):
        stem = self.dir / 'jobs' / name
        job = dict(thread=None, usage=[0, 0, 0, 0], limit=False, last='', t0=time.time())
        extra = ['-c', 'model="%s"' % model[0], '-c', 'model_reasoning_effort="%s"' % model[1]]
        tmp = ROOT / '_scratch' / 'codex-tmp' / ('%s-%d' % (self.lane, os.getpid()))
        tmp.mkdir(parents=True, exist_ok=True)
        env = dict(os.environ, TEMP=str(tmp), TMP=str(tmp))

        def session(args, text, suffix):
            events, last = Path('%s%s.jsonl' % (stem, suffix)), Path('%s%s-last.md' % (stem, suffix))
            if last.exists():
                last.unlink()
            with open(events, 'w', encoding='utf-8') as out:
                p = subprocess.Popen([cl.codex_exe(), *args, '--json', '-o', str(last), '-'], cwd=ROOT, env=env,
                                     stdin=subprocess.PIPE, stdout=out, stderr=subprocess.STDOUT, text=True,
                                     encoding='utf-8',
                                     creationflags=getattr(subprocess, 'CREATE_NEW_PROCESS_GROUP', 0))
                p.stdin.write(cl.rooted(text, ROOT))
                p.stdin.close()
                seen, grew, stalled = 0, time.time(), False
                while p.poll() is None:
                    time.sleep(15)
                    try:
                        size = events.stat().st_size
                    except OSError:
                        size = seen
                    if size != seen:
                        seen, grew = size, time.time()
                    if time.time() - grew > STALL or time.time() - job['t0'] > TIMEBOX:
                        stalled = True
                        subprocess.run(['taskkill', '/T', '/F', '/PID', str(p.pid)], capture_output=True)
                        break
            for line in events.read_text(encoding='utf-8', errors='replace').splitlines():
                try:
                    ev = json.loads(line)
                except ValueError:
                    ev = {}
                t = ev.get('type')
                if t == 'thread.started' and not job['thread']:
                    job['thread'] = ev.get('thread_id')
                if t == 'turn.completed':
                    u = ev.get('usage') or {}
                    for i, k in enumerate(('input_tokens', 'cached_input_tokens', 'output_tokens',
                                           'reasoning_output_tokens')):
                        job['usage'][i] += int(u.get(k) or 0)
                if (t in ('turn.failed', 'error') or 'error' in line[:60].lower()) and \
                        any(w in line.lower() for w in cl.LIMIT_WORDS):
                    job['limit'] = True
            job['last'] = last.read_text(encoding='utf-8', errors='replace') if last.exists() else ''
            return stalled

        def resume(text, suffix):
            job['t0'] = time.time()
            return session(['exec', 'resume', '-c', 'sandbox_mode="workspace-write"', '-c', 'tools.web_search=true',
                            *extra, job['thread']], text, suffix)

        stalled = session(['exec', '-s', 'workspace-write', '-C', str(ROOT), '-c', 'tools.web_search=true',
                           '--color', 'never', *extra], prompt, '')
        if not job['limit'] and (stalled or not job['last'].strip()) and job['thread']:
            self.log('%s: %s; resuming once' % (name, 'stalled' if stalled else 'no last message'))
            resume(cl.HUNG if stalled else cl.CARRY, '-resume')
        job['resume'] = resume
        self.usage_row(name, job)
        return job

    def usage_row(self, name, job):
        p = self.dir / 'usage.csv'
        fresh = not p.exists()
        with open(p, 'a', encoding='utf-8', newline='') as f:
            w = csv.writer(f)
            if fresh:
                w.writerow(['ended', 'job', 'limit', 'minutes', 'tokens_in', 'cached_in', 'tokens_out',
                            'reasoning_out'])
            w.writerow([now(), name, int(job['limit']), round((time.time() - job['t0']) / 60, 1), *job['usage']])

    # Windows sandbox: a file a sandboxed shell command creates is owned by CodexSandboxOnline with an ACL that the
    # job's apply_patch cannot write ("Failed to write file", 2026-12-10, on a starter s02.md that unit_skeleton.py made
    # inside the job; reproduced on a test file, and icacls /reset is refused on it). A copy made by the lead's own
    # account inherits the worktree's ACL and apply_patch writes it. So the runner makes the starters itself, outside
    # the sandbox, and before each job re-creates every file the jobs touched since the last pass.
    def starters(self, course, units):
        for u in units:
            code, out = run([PY, '-X', 'utf8', 'scripts/unit_skeleton.py', course, str(u)], timeout=600)
            if code:
                self.log('%s unit %d: unit_skeleton.py failed (the job writes the starter): %s' % (
                    course, u, out.strip()[-200:]))

    def reset_acls(self):
        """Re-create every folder and file under the job's paths that a sandboxed command made (folders too: a new
        file inside a sandbox-made folder cannot be added by apply_patch either, 2026-12-10, _scratch/reads)."""
        if os.name != 'nt':
            return
        c = getattr(self, 'current', None)
        (ROOT / '_scratch' / 'reads').mkdir(parents=True, exist_ok=True)   # made here, so the job's own adds work
        tops = [ROOT / '_scratch' / 'reads', ROOT / 'data' / 'plans' / 'stamps.csv', ROOT / 'data' / 'plans' / 'stamps.d']
        if c:
            tops += [ROOT / 'docs' / 'courses' / c, ROOT / 'data' / 'plans' / c, ROOT / 'docs' / 'reviews' / c]
        n = sum(reown_tree(t) for t in tops)
        if n:
            self.log('re-created %d file(s) and folder(s) the sandbox made, so apply_patch can write them' % n)

    def job(self, name, prompt, model):
        """Run a job, waiting out usage limits; None when STOP was seen."""
        while True:
            if self.stopped():
                self.log('STOP seen; lane ends')
                return None
            left, reset = codex_left()
            if left is not None and left <= SOFT_FLOOR:
                self.log('%s: Codex has %.1f%% left (soft stop at %.0f%%, resets_at %s); waiting 30 minutes before '
                         'starting it' % (name, left, SOFT_FLOOR, reset))
                if cl.probe_due():    # one tiny call an hour across all lanes, so an early or global reset is seen
                    self.codex(name + '-probe', 'Reply with the single word OK. Do nothing else.', cl.CHECK_MODEL)
                    self.log('rate-limit probe run (one an hour across lanes) to catch an early reset')
                end = time.time() + LIMIT_PAUSE
                while time.time() < end and not self.stopped():
                    time.sleep(60)
                continue
            self.reset_acls()
            j = self.codex(name, prompt, model)
            if not j['limit']:
                return j
            self.log('%s: usage limit; pausing %d minutes, then the job runs again' % (name, LIMIT_PAUSE // 60))
            end = time.time() + LIMIT_PAUSE
            while time.time() < end:
                if self.stopped():
                    self.log('STOP seen during the usage-limit pause; lane ends')
                    return None
                time.sleep(60)

    def checks(self, course):
        """New gate lines for the course, plus unitplan.py lines on its sNN.md files ('' when clean)."""
        code, out = run([PY, '-X', 'utf8', 'scripts/gate.py', '--course', course], timeout=3600)
        msg = '' if code == 0 else out[-4000:]
        code2, out2 = run([PY, '-X', 'utf8', 'scripts/unitplan.py', 'check', course], timeout=1200)
        bad = [ln for ln in out2.splitlines() if re.search(r's\d\d\.md', ln) and re.search(r'(?i)fail|error', ln)]
        if bad:
            msg += '\nunitplan.py check:\n' + '\n'.join(bad[:60])
        return msg.strip()

    def fix_once(self, j, course, name):
        msg = self.checks(course)
        if msg and j.get('thread'):
            self.log('%s: checks found new failures; handing them back once' % name)
            j['resume']('The runner re-ran the gate and unitplan.py check after your job. Fix every failure below '
                        'that names your unit plan files (sNN.md of this course), in those files only, then send '
                        'your last message again.\n\n' + msg, '-fix')
            msg = self.checks(course)
        if msg:
            self.log('%s: failures left after the hand-back (lead review): %s' % (name, msg.splitlines()[0][:200]))

    # ---------------------------------------------------------------- the lane
    def brief(self, role, course, units):
        code, out = run([PY, '-X', 'utf8', 'scripts/kit.py', 'brief', 'unit', role, course, *map(str, units)])
        if code:
            raise RuntimeError('kit.py brief failed: ' + out[-500:])
        note = '\n\n' + NOTE_FILE.read_text(encoding='utf-8').replace('{root}', ROOT.as_posix())
        return out + note + (READ_NOTE if role == 'read' else WRITE_NOTE if role == 'write' else '')

    def course(self, course):
        """Work every open unit of one course; True when each is ready or left for the lead."""
        self.current = course
        cl.git('fetch', '-q', 'origin', 'main')
        states, out = unit_states(course)
        st, _, _ = layer_line(out, 'Scope and sequence')
        if st != 'green':
            self.log('%s: scope and sequence is %s; the unit layer is not open, lane waits for the lead' % (course, st))
            return False
        left = sorted(n for n, s in states.items() if s == 'open')
        self.log('%s: %d units open (%s), %d ready' % (course, len(left), ' '.join(map(str, left)),
                                                       sum(1 for s in states.values() if s == 'ready')))
        run([PY, '-X', 'utf8', 'scripts/gate.py', '--course', course], timeout=3600)   # baseline on unchanged text
        for i in range(0, len(left), BATCH):
            units = left[i:i + BATCH]
            tag = '%s-u%s' % (course, '-'.join('%02d' % u for u in units))
            todo = [u for u in units if not written(course, u)]
            if todo:
                self.starters(course, todo)
                j = self.job(tag + '-write', self.brief('write', course, todo) + cl.NO_BROWSER, cl.WRITE_MODEL)
                if j is None:
                    return False
                self.fix_once(j, course, tag + '-write')
                self.commit(course, 'write unit plans %s' % ', '.join(map(str, todo)))
            for r in range(1, MAX_READS + 1):
                states, _ = unit_states(course)
                need = [u for u in units if states.get(u) == 'open']
                if not need:
                    break
                j = self.job('%s-read%d' % (tag, r), self.brief('read', course, need) + cl.NO_BROWSER, cl.CHECK_MODEL)
                if j is None:
                    return False
                self.fix_once(j, course, '%s-read%d' % (tag, r))
                self.commit(course, 'contributor read %d of unit plans %s' % (r, ', '.join(map(str, need))))
            states, _ = unit_states(course)
            lead = [u for u in units if states.get(u) == 'open']
            if lead:
                self.log('%s: units %s still not ready after %d reads; left for the lead' % (course, lead, MAX_READS))
        return True

    def run(self, courses=1):
        cl.keep_awake(True)
        self.log('lane %s starts on %s (courses allowed: %d)' % (self.lane, self.branch, courses))
        try:
            done = 0
            for c in ladders()[self.lane]:
                states, out = unit_states(c)
                st, g, n = layer_line(out, 'Unit plans')
                if n and g == n:
                    continue    # every unit green: the next grade
                if done >= courses:
                    self.log('next course %s waits (--courses %d reached)' % (c, courses))
                    break
                if not self.course(c) or self.stopped():
                    break
                done += 1
        finally:
            self.log('lane %s ends' % self.lane)
            cl.keep_awake(False)


def status(only=None):
    for lane in [only] if only else LANE_PREFIX:
        d = ROOT / '_scratch' / 'unit-lanes' / lane / 'run.log'
        last = d.read_text(encoding='utf-8').splitlines()[-1] if d.exists() else '(not run here)'
        print('%-8s %s' % (lane, last))


def self_test():
    lad = ladders()
    assert lad['library'][0] == 'library-and-research-skills-kindergarten', lad['library']
    assert lad['cs'][:3] == ['computer-science-kindergarten', 'computer-science-grade-1', 'computer-science-grade-2']
    assert 'personal-finance-grades-9-to-12' not in lad['cte'] and lad['cte'][0] == 'career-exploration-grades-6-to-8'
    assert lad['health'][0] == 'health-grades-k-to-2' and lad['pe'][-1] == 'physical-education-grades-9-to-12'
    assert all(not any(c.startswith(('music', 'visual', 'theater', 'dance', 'media')) for c in v) for v in lad.values())
    out = 'x\n  Unit plans           open       0 of 4 green\n    unit:a-k:1    open     bare\n    unit:a-k:3  ready  held\n'
    assert layer_line(out, 'Unit plans') == ('open', 0, 4)
    note = NOTE_FILE.read_text(encoding='utf-8')
    assert 'Never run git' in note and 'apply_patch' in note and '{root}' in note and '—' not in note + __doc__
    import tempfile
    global SESSIONS
    keep = SESSIONS
    with tempfile.TemporaryDirectory() as t:
        SESSIONS = Path(t)
        d = SESSIONS / '2026' / '12' / '10'
        d.mkdir(parents=True)
        later = int(time.time()) + 3600
        (d / 'rollout-x.jsonl').write_text('{"x":1}\n{"rate_limits":{"primary":{"used_percent":40.0,"resets_at":%d},'
                                           '"secondary":{"used_percent":98.5,"resets_at":%d}}}\n' % (later, later + 1),
                                           encoding='utf-8')
        assert codex_left() == (1.5, later + 1), codex_left()
        # Both windows past their reset: refilled, even though the log still says 98.5 used.
        (d / 'rollout-x.jsonl').write_text('{"rate_limits":{"primary":{"used_percent":99.0,"resets_at":5},'
                                           '"secondary":{"used_percent":98.5,"resets_at":9}}}\n', encoding='utf-8')
        assert codex_left() == (100.0, None), codex_left()
        f = Path(t) / 'old.md'
        f.write_text('kept\n', encoding='utf-8')
        assert reown(f) == 0 and reown(f, force=True) == 1 and f.read_text(encoding='utf-8') == 'kept\n'
        sub = Path(t) / 'tree' / 'inner'
        sub.mkdir(parents=True)
        (sub / 'a.md').write_text('a\n', encoding='utf-8')
        assert reown_tree(Path(t) / 'tree') == 0
        assert reown_tree(Path(t) / 'tree', force=True) == 3 and (sub / 'a.md').read_text(encoding='utf-8') == 'a\n'
        assert not (Path(t) / 'tree.sandbox-old').exists()
        (d / 'rollout-x.jsonl').write_text('{"rate_limits":null}\n', encoding='utf-8')
        assert codex_left() == (None, None), codex_left()
    SESSIONS = keep
    print('self-test ok')


def main(a):
    ap = argparse.ArgumentParser()
    ap.add_argument('--self-test', action='store_true')
    sub = ap.add_subparsers(dest='cmd')
    p = sub.add_parser('run')
    p.add_argument('lane', choices=sorted(LANE_PREFIX))
    p.add_argument('--courses', type=int, default=1)
    p.add_argument('--stop-dir')
    sub.add_parser('ladders')
    p = sub.add_parser('status')
    p.add_argument('lane', nargs='?')
    o = ap.parse_args(a)
    if o.self_test:
        self_test()
    elif o.cmd == 'run':
        Lane(o.lane, o.stop_dir).run(o.courses)
    elif o.cmd == 'ladders':
        for k, v in ladders().items():
            print('%-8s %s' % (k, ' > '.join(v)))
    elif o.cmd == 'status':
        status(o.lane)
    else:
        ap.print_help()


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
