r"""Curio Class fix pool (2026-12-02, Lemay: "start them on fixes now"). Applies ONLY the align edits of DONE triage
reports, one fresh Codex session per line, each worker in its own git worktree, one pull request per line.

    python -X utf8 _scratch\codex-night\fix_pool.py --workers 6        (from S:\CurioClass)

Lines: fix-reads.txt, "fix <source> <triage report> [<triage report> ...]", tags x1, x2, ... It is rebuilt before
every pick: each DONE triage report with align > 0 whose source has no line yet gets one (the two progx-science
triages share one line). Claims and done marks use the readers' claims\ and done\ folders (tags x<n>).

Per line: worktree S:\CurioClass-fix-<k> (from the main repository's object store; the main checkout is never changed),
branch lead/fix-<source> from origin/main, Codex applies the align Edit lines verbatim (skips any whose current
text no longer matches) and their exact-text ripples, never runs git. The python then reverts any change outside the
allowed files, commits, merges origin/main, pushes, opens the PR with auto-merge and writes reports\x<n>-fix-<source>.md.
Owner, stale and disagree findings are never applied. Never: Arts and Music files, docs/reviews/ (records),
data/plans/stamps.csv, data/plans/*/day-marks.csv.
Merged PRs are listed in rereads-pending.txt (the re-read line for that source). The progression pool queues each one
itself (rereads.py) once its sync brings the merge into S:\CurioClass, unless that line already passed on that text.
Create _scratch\codex-night\STOP-FIX to end every fix worker after its current line.
"""
import argparse
import datetime as dt
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path


def small_tmp_env():
    """Environment for codex exec with TEMP/TMP pointed at a small folder of its own. The Windows sandbox grants itself
    write access to TEMP before every command; on the user's Temp (tens of thousands of leftover entries) that grant
    took minutes per command and piled up across workers (2026-12-02)."""
    d = Path(r'S:\CurioClass\_scratch\codex-tmp') / str(os.getpid())
    d.mkdir(parents=True, exist_ok=True)
    return dict(os.environ, TEMP=str(d), TMP=str(d))

ROOT = Path.cwd()
HERE = ROOT / '_scratch' / 'codex-night'
REPORTS = HERE / 'reports'
LOG = HERE / 'fix.log'
FIXQ = HERE / 'fix-reads.txt'
MODEL, EFFORT = os.environ.get('CURIO_CODEX_MODEL', 'gpt-6.3-astra'), os.environ.get('CURIO_CHECK_EFFORT', 'high')  # as codex_lane, 2026-12-11
LIMIT_WORDS = ('usage limit', 'rate limit', 'rate_limit', 'quota', 'try again at')
STALE = 4 * 3600
PY = sys.executable
ATTR = ('<!-- claude-projects-attribution: {"github_login":"LochLogic"} -->\n'
        '_Requested by **Lemay** · [project thread](https://claude.ai/code/project/chan_013YavbowNTiiy77YnsPD5po'
        '?thread=cmsg_013YavbowNTiiy77YnsPD5po8YtqnMxJ5Bdh1hJYzmqHo1)_\n\n')
sys.path.insert(0, str(ROOT / 'scripts'))
import subjects  # noqa: E402
# Arts and Music, by the course list's subject column: its course homes and read folders, and the arts folder itself
ARTS = (r'(?:^|/)arts(?:/|\.|$)|(?:^|/)(?:courses|data/plans|docs/reviews)/(?:%s)(?:/|$)'
        % '|'.join(sorted(map(re.escape, subjects.arts_courses()))))
FORBIDDEN = re.compile(ARTS +
                       r'|^docs/reviews/|^data/plans/stamps\.csv$|^data/plans/stamps\.d/|^data/plans/[^/]+/day-marks\.csv$|^data/progressions/arts'
                       # section_run's NEVER list, and decision records
                       r'|math-4|ela-6|^\.claude/|^docs/Return/|Gemini|closet/words/|^data/media-manifest\.txt$'
                       r'|^data/docs-manifest\.txt$|^docs/agents/decisions/',
                       re.I)


def log(s):
    line = '%s [%d] %s' % (dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), os.getpid(), s)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(line + '\n')


def git(cwd, *args, check=False, timeout=600):
    for attempt in range(5):                     # the worktrees share one repository: retry a held lock
        p = subprocess.run(['git', *args], cwd=cwd, capture_output=True, text=True, encoding='utf-8',
                           errors='replace', timeout=timeout)
        if p.returncode == 0 or 'lock' not in (p.stderr or '').lower():
            break
        time.sleep(3 + 4 * attempt)
    if check and p.returncode:
        raise RuntimeError('git %s: %s' % (' '.join(args), (p.stderr or p.stdout).strip()[:300]))
    return p


CSV_OK = re.compile(r'^data/(progressions/(parts/)?[^/]+|plans/[^/]+/[^/]+)\.csv$')


def markers_staged(wt):
    """True when the staged change adds a conflict marker line anywhere."""
    d = git(wt, 'diff', '--cached', '-U0').stdout
    return any(ln.startswith('+<<<<<<<') or ln.startswith('+>>>>>>>') for ln in d.splitlines())


def resolve_csv_merge(wt):
    """In a conflicted merge, resolve each conflicted CSV under data/progressions or data/plans cell by cell
    (csv_merge.py). Returns (True, notes) when every conflict was resolved and staged; else (False, notes)."""
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    from csv_merge import merge_text
    files = [f for f in git(wt, 'diff', '--name-only', '--diff-filter=U').stdout.splitlines() if f.strip()]
    if not files:
        return False, ['no conflicted files']
    if any(not CSV_OK.match(f) for f in files):
        return False, ['conflicts outside the plan and progression CSVs: ' + ', '.join(files)]
    notes = []
    for f in files:
        st = {}
        for n in (1, 2, 3):
            r = subprocess.run(['git', 'show', ':%d:%s' % (n, f)], cwd=wt, capture_output=True)
            if r.returncode:
                return False, ['%s: stage %d missing' % (f, n)]
            st[n] = r.stdout.decode('utf-8')
        text, bad = merge_text(st[1], st[2], st[3])
        if text is None:
            return False, ['%s: %s' % (f, '; '.join(bad))]
        (wt / f).write_bytes(text.encode('utf-8'))
        git(wt, 'add', '--', f, check=True)
        notes.append('%s merged cell by cell' % f)
    return True, notes


def merge_main(wt):
    """Merge origin/main into the checked-out branch; resolve plan/progression CSV conflicts. (ok, note)."""
    git(wt, 'fetch', '-q', 'origin', 'main')
    if git(wt, 'merge', '-q', '--no-edit', 'origin/main').returncode == 0:
        return True, ''
    ok, notes = resolve_csv_merge(wt)
    if ok and not markers_staged(wt) and git(wt, 'commit', '-q', '--no-edit').returncode == 0:
        return True, 'merged origin/main; ' + '; '.join(notes)
    git(wt, 'merge', '--abort')
    return False, '; '.join(notes) or 'conflict markers left'


def day_check(wt, files):
    """lesson.py's own day checks on the changed day files. Returns the FAIL lines (empty when they pass)."""
    days = [f for f in files if re.match(r'^courses/.+/d\d+\.md$', f)]
    if not days:
        return []
    p = subprocess.run([PY, '-X', 'utf8', str(HERE / 'day_check.py'), str(wt), *days], cwd=wt, capture_output=True,
                       text=True, encoding='utf-8', errors='replace', timeout=600)
    return [ln.strip() for ln in (p.stdout + p.stderr).splitlines() if 'FAIL' in ln or 'Traceback' in ln]


def refresh_open_prs():
    """Bring each open fix PR that conflicts with main up to date (merge origin/main, resolve CSVs cell by cell,
    plain push, never force). Worker 1 only, at most every 10 minutes."""
    stamp = HERE / 'refresh.stamp'
    if stamp.exists() and time.time() - stamp.stat().st_mtime < 600:
        return
    stamp.write_text(str(time.time()))
    f = HERE / 'fix-prs.txt'
    if not f.exists():
        return
    wt = Path(r'S:\CurioClass-fix-sync')
    if not (wt / '.git').exists():
        git(ROOT, 'worktree', 'prune')
        git(ROOT, 'worktree', 'add', '--detach', str(wt), 'origin/main', check=True)
    open_prs = []
    for ln in f.read_text(encoding='utf-8').splitlines():
        parts = ln.split()
        if len(parts) < 3 or not parts[2].startswith('http'):
            continue
        code, st = gh('pr', 'view', parts[2], '--json', 'state,mergeable,headRefName', '--jq',
                      '.state + " " + .mergeable + " " + .headRefName', cwd=ROOT)
        bits = st.split()
        if len(bits) >= 3 and bits[0] == 'OPEN':
            open_prs.append((parts[2], bits[2]))
        if len(bits) < 3 or bits[0] != 'OPEN' or bits[1] != 'CONFLICTING':
            continue
        branch = bits[2]
        git(wt, 'merge', '--abort')
        git(wt, 'reset', '-q', '--hard')
        if git(wt, 'fetch', '-q', 'origin', branch).returncode:
            continue
        head = git(wt, 'rev-parse', 'FETCH_HEAD').stdout.strip()
        git(wt, 'checkout', '-q', '--detach', head)
        ok, note = merge_main(wt)
        if not ok:
            log('%s: conflicts with main left for the lead (%s)' % (parts[2], note[:300]))
            continue
        push = git(wt, 'push', '-q', 'origin', 'HEAD:refs/heads/%s' % branch)
        log('%s: %s' % (parts[2], ('brought up to date with main (%s)' % note[:200]) if push.returncode == 0
                         else 'push of the merge failed: ' + push.stderr.strip()[:200]))
    queue_gate_repairs(open_prs)


COURSE_OF = re.compile(r'^(?:courses|docs/courses|data/plans)/([^/]+)/')
NOT_REPAIRABLE = re.compile(r'signed|stamp|day-marks|changed upstream|never-touch|orphan|' + ARTS, re.I)


class _Rep:                                      # every FAIL-NEW line is repairable unless NOT_REPAIRABLE matches
    def search(self, x):
        return not NOT_REPAIRABLE.search(x)


REPAIRABLE = _Rep()


def touched_courses(wt, files):
    return sorted({m.group(1) for f in files for m in [COURSE_OF.match(f)] if m and (wt / 'data' / 'plans' /
                                                                                  m.group(1)).is_dir()})


def gate_lines(wt, courses):
    """FAIL lines of the course lesson gates (plan.py check and lesson_course.py), as a set of stripped lines."""
    out = set()
    for c in courses:
        for cmd in (['scripts/plan.py', 'check', c], ['scripts/lesson_course.py', c]):
            try:
                r = subprocess.run([PY, '-X', 'utf8', *cmd], cwd=wt, capture_output=True, text=True, encoding='utf-8',
                                   errors='replace', timeout=1200)
            except subprocess.TimeoutExpired:
                continue
            out |= {ln.strip() for ln in (r.stdout + r.stderr).splitlines() if re.search(r'\bFAIL\b', ln)
                    and not re.search(r'\b0 failure', ln)}
    return out


def gate_new_uncommitted(wt, files):
    """New gate FAIL lines that the uncommitted changes in wt add to the touched courses (base: the same tree with
    the changes stashed)."""
    courses = touched_courses(wt, files)
    if not courses:
        return []
    after = gate_lines(wt, courses)
    saved = {}                                   # no git stash: the worktrees share one stash stack
    for f in files:
        fp = wt / f
        saved[f] = fp.read_bytes() if fp.exists() else None
    try:
        for f in files:
            if git(wt, 'checkout', 'HEAD', '--', f).returncode and saved[f] is not None:
                (wt / f).unlink()                # a file new in this change
        before = gate_lines(wt, courses)
    finally:
        for f, b in saved.items():
            if b is None:
                try:
                    (wt / f).unlink()
                except OSError:
                    pass
            else:
                (wt / f).write_bytes(b)
    return sorted(after - before)


REPAIR_PROMPT = r"""You are a gate repairer for Curio Class, working in {wt}. Earlier edits on this branch made the course
gates report the FAIL lines below. Fix only what these lines name, and keep the meaning of the edits.

Rules, all of them hard:
- Never run git. Touch only these files: {files}, and your output file {out}. Never touch Arts and Music files, or
  anything under docs/reviews/.
- Word caps: shorten the wording of the named part until it is under its cap. Keep the substance of the fix; cut
  repetition and filler first.
- Long sentences (grades 3 to 5 keep to 15 words): split them into shorter sentences; do not drop content.
- "shows" / goal / exit lines: bring the day's goal and shows in data/plans/<course>/days.csv, the day file's header,
  and the day's exits (items.csv) into agreement. Prefer changing the shows cell to match the goal and the exits that
  exist. Only name items that exist as exits of that day or end-of-unit items. Do not invent new item rows unless a
  FAIL line can be fixed no other way.
- Keep every file's encoding, line endings, CSV quoting and column count.
- Make edits with apply_patch, or a short script that edits ONE file per command; never more than about 20,000
  characters in one call; never eval or code built from strings.
- Do not try to run the course checks yourself (the Python you can reach lacks their libraries); the runner re-checks
  after you and sends back anything still failing.
- Duplicate items (same stem, or same numbers, as another item): make the second item distinct with a new stem or new
  numbers that test the same thing; never delete an item.
- Agreement lines ("Tomorrow" sends work to a day, the last At home part, the exit slot, materials.csv day lists): make
  the day file, days.csv, items.csv and materials.csv agree with what the day now actually does.
- If the sandbox refuses a plain, small command, write STATUS: DENIED with the command and error, then stop.

FAIL lines to fix:
{fails}

Write {out}: first line exactly "STATUS: DONE" (or BLOCKED or DENIED), then one line per FAIL line: fixed, or not
fixed and why. No em dashes. Write "Curio Class" in full. When the file is written, stop.
"""


def codex_exec(wt, prompt, tag, out):
    last = HERE / 'last' / ('%s.txt' % tag)
    last.parent.mkdir(exist_ok=True)
    while True:
        p = subprocess.run([codex(), 'exec', '-s', 'workspace-write', '-C', str(wt), '-c', 'model="%s"' % MODEL,
                            '-c', 'model_reasoning_effort="%s"' % EFFORT, '-c', 'mcp_servers.node_repl.enabled=false',
                            '-c', 'mcp_servers.cua_repl={command="cmd",enabled=false}',
                            '-o', str(last), '-'],
                           input=prompt, capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=wt,
                           timeout=3 * 3600, env=small_tmp_env())
        o = (p.stdout or '') + (p.stderr or '')
        if any(w in o.lower() for w in LIMIT_WORDS) and not out.exists():
            log('line %s: usage limit, waiting 30 minutes' % tag)
            time.sleep(1800)
            try:
                os.utime(HERE / 'claims' / tag)
            except OSError:
                pass
            continue
        return p


def repair_pass(wt, tag, fails, allowed, n):
    """One Codex repair pass on the uncommitted (or checked-out) tree. Reverts anything outside allowed.
    Returns the repair report text."""
    scratch = wt / '_scratch' / 'fix'
    scratch.mkdir(parents=True, exist_ok=True)
    shutil.copy2(HERE / 'day_check.py', scratch / 'day_check.py')
    out = scratch / ('%s-repair-%d.md' % (tag, n))
    if out.exists():
        out.unlink()
    prompt = REPAIR_PROMPT.format(wt=wt, out=out.relative_to(wt), files=', '.join(sorted(allowed)),
                                  fails='\n'.join('- ' + f for f in fails))
    codex_exec(wt, prompt, '%s-r%d' % (tag, n), out)
    for ln in git(wt, 'status', '--porcelain').stdout.splitlines():
        c = ln[3:].strip().strip('"')
        if c.startswith('_scratch/'):
            continue
        if c not in allowed or FORBIDDEN.search(c):
            if git(wt, 'checkout', '--', c).returncode:
                try:
                    (wt / c).unlink()
                except OSError:
                    pass
    return out.read_text(encoding='utf-8-sig', errors='replace') if out.exists() else '(no repair report)'


def repair_allowed(wt, files):
    allowed = set(files)
    for c in touched_courses(wt, files):
        for f in ('days.csv', 'items.csv', 'materials.csv'):
            if (wt / 'data' / 'plans' / c / f).exists():
                allowed.add('data/plans/%s/%s' % (c, f))
    return allowed


def gate_fail_lines(branch):
    """(sha, run id, FAIL-NEW lines) of the newest finished site/gate run of a branch that failed, else None."""
    code, out = gh('run', 'list', '--branch', branch, '--workflow', 'site.yml', '--limit', '1', '--json',
                   'databaseId,conclusion,status,headSha', '--jq',
                   r'.[0] | "\(.databaseId) \(.status) \(.conclusion) \(.headSha)"', cwd=ROOT)
    bits = out.split()
    if code or len(bits) < 4 or bits[1] != 'completed' or bits[2] != 'failure':
        return None
    code, logtxt = gh('run', 'view', bits[0], '--log-failed', cwd=ROOT)
    lines = []
    for ln in logtxt.splitlines():
        m = re.search(r'FAIL-NEW (.*)$', ln)
        if m and m.group(1).strip() not in lines:
            lines.append(m.group(1).strip())
    return bits[3], bits[0], lines


def queue_gate_repairs(open_prs):
    """For each open fix PR whose newest gate run failed: queue a repair line (at most two per branch); FAIL-NEW
    lines that are not word caps, sentence length or shows/goal/exit are logged for the lead, not repaired."""
    done = HERE / 'repairs.txt'
    seen = done.read_text(encoding='utf-8').split('\n') if done.exists() else []
    for url, branch in open_prs:
        r = gate_fail_lines(branch)
        if not r:
            continue
        sha, run_id, lines = r
        key = '%s %s' % (branch, sha[:9])
        if key in seen:
            continue
        with open(done, 'a', encoding='utf-8') as f:
            f.write(key + '\n')
        if sum(1 for x in seen if x.startswith(branch + ' ')) >= 2:
            log('%s: gate still failing after two repairs; left for the lead (run %s)' % (url, run_id))
            continue
        fix = [x for x in lines if REPAIRABLE.search(x)]
        other = [x for x in lines if not REPAIRABLE.search(x)]
        if other:
            log('%s: gate FAIL-NEW lines not repaired, for the lead: %s' % (url, ' || '.join(other)[:1500]))
        if not fix:
            if not lines:
                log('%s: gate failed (run %s) with no FAIL-NEW lines; left for the lead' % (url, run_id))
            continue
        (HERE / 'repairs').mkdir(exist_ok=True)
        (HERE / 'repairs' / ('%s-%s.txt' % (branch.replace('/', '_'), sha[:9]))).write_text('\n'.join(fix) + '\n',
                                                                                         encoding='utf-8')
        with open(FIXQ, 'a', encoding='utf-8') as f:
            f.write('repair %s %s %s\n' % (branch, sha[:9], url))
        log('%s: gate failed (run %s); repair line queued for %d FAIL-NEW line(s)' % (url, run_id, len(fix)))


def run_repair(tag, row, k):
    branch, sha7, url = row[1], row[2], row[3]
    fails = [x for x in (HERE / 'repairs' / ('%s-%s.txt' % (branch.replace('/', '_'), sha7))).read_text(
        encoding='utf-8').splitlines() if x.strip()]
    wt = worktree(k)
    git(wt, 'merge', '--abort')
    git(wt, 'reset', '-q', '--hard')
    git(wt, 'clean', '-fdq', '-e', '_scratch/')
    git(wt, 'fetch', '-q', 'origin', 'main', check=True)
    git(wt, 'fetch', '-q', 'origin', branch, check=True)
    head = git(wt, 'rev-parse', 'FETCH_HEAD').stdout.strip()
    git(wt, 'checkout', '-q', '--detach', head, check=True)
    files = [f for f in git(wt, 'diff', '--name-only', 'origin/main...HEAD').stdout.splitlines() if f.strip()]
    allowed = repair_allowed(wt, files)
    courses = touched_courses(wt, files)
    git(wt, 'checkout', '-q', '--detach', 'origin/main', check=True)
    base = gate_lines(wt, courses)
    git(wt, 'checkout', '-q', '--detach', head, check=True)
    notes = []
    for n in (1, 2):
        notes.append(repair_pass(wt, tag, fails, allowed, n))
        remaining = sorted(gate_lines(wt, courses) - base)
        if not remaining:
            break
        fails = remaining
    kept = [ln[3:].strip().strip('"') for ln in git(wt, 'status', '--porcelain').stdout.splitlines()
            if not ln[3:].startswith('_scratch/')]
    rep = REPORTS / ('%s-repair-%s.md' % (tag, branch.split('/')[-1]))
    text = '\n\n'.join(notes) + '\n\n## Runner\n- Branch: %s (was %s)\n- Files changed: %s\n- Gate lines still new after ' \
           'the repair: %s\n' % (branch, head[:9], ', '.join(kept) or 'none',
                                  ('\n  - ' + '\n  - '.join(remaining)) if remaining else 'none')
    if not kept:
        rep.write_text(text + '- No commit.\n', encoding='utf-8')
        log('line %s: repair of %s changed nothing' % (tag, url))
        return 'NOCHANGE'
    git(wt, 'add', '--', *kept, check=True)
    if markers_staged(wt):
        rep.write_text(text + '- No commit: conflict markers.\n', encoding='utf-8')
        return 'FAILED'
    git(wt, 'commit', '-q', '-m', 'Gate repair for %s: caps, sentence length and shows/goal agreement\n\nFixes the '
        'FAIL-NEW lines the gate reported on %s, keeping the meaning of the fixes.\n\n'
        'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n' % (branch, sha7), check=True)
    ok_m, note_m = merge_main(wt)
    text += '- Merge of origin/main: %s\n' % (note_m or 'clean') if ok_m else '- Merge of origin/main: conflict, left (%s)\n' % note_m
    push = git(wt, 'push', '-q', 'origin', 'HEAD:refs/heads/%s' % branch)
    if push.returncode:
        rep.write_text(text + '- Push failed: %s\n' % push.stderr.strip()[:300], encoding='utf-8')
        log('line %s: repair push failed for %s' % (tag, url))
        return 'FAILED'
    rep.write_text(text + '- Pushed to %s (no force).\n' % branch, encoding='utf-8')
    log('line %s: repair pushed to %s (%s), %d gate line(s) left' % (tag, branch, url, len(remaining)))
    return 'DONE'


def codex():
    exe = shutil.which('codex.cmd') or shutil.which('codex')
    if not exe:
        sys.exit('codex is not on PATH')
    return exe


# ------------------------------------------------------------------ queue

def triage_reports():
    """{source: [triage report names]} for DONE triage reports with at least one align finding."""
    out = {}
    for f in sorted(REPORTS.glob('t*-triage-*.md'), key=lambda p: int(re.match(r't(\d+)', p.name).group(1))):
        t = f.read_text(encoding='utf-8-sig', errors='replace')
        if not t.lstrip().upper().replace('*', '').startswith('STATUS: DONE'):
            continue
        m = re.search(r'Counts: align (\d+)', t)
        if not m or int(m.group(1)) == 0:
            continue
        src = f.name.split('-triage-', 1)[1][:-3]           # v34-prog-english-language-arts-3
        key = re.sub(r'^[vpgrf]\d+-', '', src)              # prog-english-language-arts-3, frame-math-grade-3
        out.setdefault(key, []).append(f.name)
    return out


def load_queue():
    lock = HERE / 'claims' / 'fix-queue.lock'
    for _ in range(60):                          # one writer at a time, or two workers add the same lines
        try:
            os.mkdir(lock)
            break
        except FileExistsError:
            if time.time() - lock.stat().st_mtime > 120:
                os.rmdir(lock)
            time.sleep(1)
    try:
        return _load_queue()
    finally:
        try:
            os.rmdir(lock)
        except OSError:
            pass


def _load_queue():
    rows = []
    if FIXQ.exists():
        rows = [ln.split() for ln in FIXQ.read_text(encoding='utf-8-sig').splitlines()
                if ln.strip() and not ln.lstrip().startswith('#')]
    have = {r[1] for r in rows}
    tr = triage_reports()
    new = [('fix', k, v) for k, v in tr.items() if k not in have]
    # owner decisions that arrive after a source's align line ran get a line of their own (fixowner)
    dec = decisions()
    tagged = [('x%d' % i, r) for i, r in enumerate(rows, 1)]
    for k, v in tr.items():
        n = sum(len(dec.get(rep_tag(r), [])) for r in v)
        if not n:
            continue
        first = next((t for t, r in tagged if r[0] == 'fix' and r[1] == k), None)
        if first is None or not (HERE / 'done' / first).exists():
            continue                             # the align line has not finished: it applies them itself
        inc = HERE / 'decs' / k
        if inc.exists() and int(inc.read_text().strip() or 0) >= n:
            continue                             # that line already carried every decision
        if not align_pr_settled(k):
            continue                             # wait until its align PR has merged, so the two never collide
        key = 'owner-%s-%d' % (k, n)
        if key not in have:
            new.append(('fixowner', key, v))
    if new:
        with open(FIXQ, 'a', encoding='utf-8') as f:
            for kind, k, v in new:
                f.write('%s %s %s\n' % (kind, k, ' '.join(v)))
        rows += [[kind, k] + v for kind, k, v in new]
    return [('x%d' % i, r) for i, r in enumerate(rows, 1)]


def align_pr_settled(source):
    """True when the align line of this source opened no PR, or its PR has merged (sweep_merged records merges)."""
    f = HERE / 'fix-prs.txt'
    urls = [ln.split()[2] for ln in f.read_text(encoding='utf-8').splitlines()
            if len(ln.split()) > 2 and ln.split()[1] == source] if f.exists() else []
    pend = HERE / 'rereads-pending.txt'
    merged = pend.read_text(encoding='utf-8') if pend.exists() else ''
    return all(u in merged for u in urls)


def rep_tag(report):
    return report.split('-', 1)[0]               # t11


def decisions():
    """{triage tag: [decision lines]} from owner-decisions.txt lines "apply t11#6 option A ...". skip/hold lines and
    anything else are ignored."""
    f = HERE / 'owner-decisions.txt'
    out = {}
    if f.exists():
        for ln in f.read_text(encoding='utf-8-sig').splitlines():
            m = re.match(r'\s*apply\s+(t\d+)#(\d+)\b', ln, re.I)
            if m:
                out.setdefault(m.group(1).lower(), []).append(ln.strip())
    return out


def decided_numbers(reports):
    dec = decisions()
    return {(rep_tag(r), int(re.match(r'\s*apply\s+t\d+#(\d+)', d, re.I).group(1)))
            for r in reports for d in dec.get(rep_tag(r), [])}


def claim(tag):
    c = HERE / 'claims' / tag
    try:
        os.mkdir(c)
        return True
    except FileExistsError:
        try:
            if time.time() - c.stat().st_mtime > STALE:
                moved = c.with_name('%s.stale-%d' % (tag, os.getpid()))
                os.rename(c, moved)
                os.rmdir(moved)
                os.mkdir(c)
                return True
        except OSError:
            pass
        return False


# ------------------------------------------------------------------ one line

FIX_PROMPT = r"""You are a fix applier for Curio Class, working in {wt}. Assume the folder is current. You apply edits that
earlier readers wrote; you judge nothing new and add nothing of your own.

Rules, all of them hard:
- Never run git. Never touch any file except: the files named in the Edit lines below, the files named in the Ripple
  lines of those same findings, and your output file {out}. Never touch Arts and Music files: a path with a folder
  named exactly "arts", the folders of a course whose subject is arts in data/plans/course-list.csv, or
  data/progressions/arts*. English language arts is NOT Arts and Music: english-language-arts-* folders, ela.csv and
  every other ELA path are allowed and must be edited like any other subject. Never touch anything under
  docs/reviews/ or docs/agents/decisions/ (those are records of what was said), data/plans/stamps.csv, any
  data/plans/*/day-marks.csv, any path containing math-4 or ela-6 (old pilots), .claude/, docs/Return/, Gemini,
  closet/words/, data/media-manifest.txt or data/docs-manifest.txt. Skip such an edit and record it as skipped.
- {scope}
- An Edit line is "file | current text | new text". Replace the current text with the new text exactly, once, in
  that file. For a CSV row given by skill_id or row id and column, change only that cell. If the current text does not
  occur exactly (or occurs more than once and the line number does not settle which), do not guess: skip that edit
  and record it as skipped with the reason.
- A Ripple line lists other files whose wording repeats the old text. In each, replace only an exact (or exact up to
  line wrapping) repeat of an edit's current text with that edit's new text, keeping the file's own formatting. If the
  repeat is not exact, leave it and record it under "Ripple left".
- Keep every file's encoding, line endings, CSV quoting and column count. Do not reflow paragraphs or reformat tables.
- Day files (courses/<course>/<unit>/dNNN.md) have word caps (teacher page about 15 words per class minute, 750 for a
  50-minute day; "Before class" 80) and, for grades 3 to 5, sentences of at most 15 words. When an edit adds words to a
  day file, keep your new wording short enough to stay within those limits. Do not try to run the course checks
  yourself (the Python you can reach lacks their libraries); the runner checks after you and sends back any failure.
- You may run read-only commands one at a time in the shell (no subprocess from Python). Make the edits with
  apply_patch, or with a short script that edits ONE file per command. Never put more than about 20,000 characters in
  one command or tool call, never batch several files' contents into one call, never use eval, new Function or other
  code built from strings, and do not use a JavaScript REPL: a call that is too large or builds code
  from strings is refused by the reviewer. If one call is refused for size or form, split it smaller and go on. Only if
  the sandbox or the system refuses a plain, small edit or command, write the output with STATUS: DENIED, the command
  and error, then stop.

The triage reports to apply (read each in full): {reports}
{owner}

Write {out} in this shape:
   STATUS: DONE   (or BLOCKED or DENIED). The first line of the file must be exactly that line.
   Counts: applied N, skipped N, ripple edits N, ripple left N.
   Applied: one line per edit: report, finding number, file, short note.
   Skipped: one line per skipped edit with the reason (text not found, ambiguous, forbidden path).
   Ripple edits: file:line, one per line.  Ripple left: file:line and why.
No em dashes. Write "Curio Class" in full. When the file is written, stop.
"""


def frame_home(source):
    """docs/courses/<course>/ for a frame fix line (source frame-<course> or frame-<course>-r<N>), else None."""
    m = re.match(r'^frame-(.+?)(?:-r\d+)?$', source)
    return 'docs/courses/%s/' % m.group(1) if m else None


def allowed_files(reports, align=True, owner=()):
    """Files named in the Edit and Ripple lines of the align findings (align=True) and of the decided owner findings
    (owner: {(triage tag, finding number)}), repository-relative with forward slashes."""
    files = set()
    for name in reports:
        t = (REPORTS / name).read_text(encoding='utf-8-sig', errors='replace')
        for blk in re.split(r'\n### ', t)[1:]:
            head = blk.split('\n', 1)[0]
            num = re.match(r'\s*(?:Finding\s+)?(\d+)', head)
            is_align = re.search(r'\|\s*align\s*\|', head, re.I)
            is_owner = re.search(r'\|\s*owner\s*\|', head, re.I) and num and (rep_tag(name), int(num.group(1))) in owner
            if not ((align and is_align) or is_owner):
                continue
            for ln in re.findall(r'^(?:Edit|Ripple):.*$', blk, re.M):
                for p in re.findall(r'[A-Za-z0-9_.\-/\\]+\.(?:md|csv|json|html|txt|yml|yaml|py)', ln):
                    files.add(p.replace('\\', '/').lstrip('./`'))
    return files


def read_nodes(reports):
    """The stamp nodes the triaged reads covered (each triage's Source report, its read-hashes footer), for the PR body's
    <!-- nodes: ... --> line that the Dashboard (stamp.open_prs) uses to show the fix PR as open on those nodes."""
    import json
    out = []
    for name in reports:
        t = (REPORTS / name).read_text(encoding='utf-8-sig', errors='replace')
        m = re.search(r'^Source:\s*(\S+)', t, re.M)
        src = REPORTS / re.split(r'[\\/]', m.group(1).strip())[-1] if m else None
        if src and src.exists():
            f = re.search(r'<!-- read-hashes (\{.*\}) -->', src.read_text(encoding='utf-8-sig', errors='replace'))
            if f:
                out += [n for n in json.loads(f.group(1)) if n not in out]
    return out


def worktree(k):
    wt = Path(r'S:\CurioClass-fix-%s' % k)
    if not (wt / '.git').exists():
        git(ROOT, 'worktree', 'prune')
        git(ROOT, 'worktree', 'add', '--detach', str(wt), 'origin/main', check=True)
    return wt


def gh(*args, cwd):
    exe = shutil.which('gh')
    if not exe:
        return 1, 'no gh on PATH'
    try:
        p = subprocess.run([exe, *args], cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace',
                           timeout=180)
        return p.returncode, ((p.stdout or '') + (p.stderr or '')).strip()
    except subprocess.TimeoutExpired:
        return 1, 'gh timed out'


def run_fix(tag, row, k, resume=False):
    """resume=True: the Codex edits are already in the worktree (a line that stopped as BLOCKED on a check the runner
    now repairs); skip the reset and the Codex run and go straight to the guard, gate repair, commit, push and PR."""
    kind, source, reports = row[0], row[1], row[2:]
    owner_only = kind == 'fixowner'
    decided = decided_numbers(reports)
    dec_lines = [d for r in reports for d in decisions().get(rep_tag(r), [])]
    wt = worktree(k)
    branch = 'lead/fix-%s' % source
    if not resume:
        git(wt, 'fetch', '-q', 'origin', 'main', check=True)
        git(wt, 'reset', '-q', '--hard')
        git(wt, 'clean', '-fdq', '-e', '_scratch/')
        git(wt, 'checkout', '-q', '--detach')
        co = git(wt, 'checkout', '-q', '--no-track', '-B', branch, 'origin/main')
        held = re.search(r"already used by worktree at '([^']+)'", co.stderr or '')
        if held:                                 # left there by an interrupted run: free it and retry
            git(Path(held.group(1)), 'checkout', '-q', '--detach')
            co = git(wt, 'checkout', '-q', '--no-track', '-B', branch, 'origin/main')
        if co.returncode:
            raise RuntimeError('git checkout %s: %s' % (branch, co.stderr.strip()[:300]))
    scratch = wt / '_scratch' / 'fix'
    scratch.mkdir(parents=True, exist_ok=True)
    for r in reports:
        shutil.copy2(REPORTS / r, scratch / r)
    shutil.copy2(HERE / 'day_check.py', scratch / 'day_check.py')
    out = scratch / ('%s-fix-%s.md' % (tag, source))
    if out.exists() and not resume:
        out.unlink()
    if owner_only:
        scope = ('Apply every finding whose verdict is "align" that is not yet in the files (an earlier run applied most '
                 'of them: where the new text of an edit is already there, record it as skipped, already applied), and the '
                 'owner findings decided below. Skip every other owner finding, and every stale and disagree finding.')
    else:
        scope = ('Apply every finding whose verdict is "align", and the owner findings decided below (if any). Skip '
                 'every other owner finding, and every stale and disagree finding.')
    home = frame_home(source)
    if home:
        scope += (' This is a course frame fix: make Edit and Ripple changes only under %s. A Ripple or Edit in any other '
                  'file (another course, the course\'s data/plans files, a progression or its parts) is not made: list it '
                  'under "Ripple left" with the reason "outside the frame\'s home".' % home)
    owner = ''
    if dec_lines:
        owner = ('\nOwner decisions (from the lead, for the owner). Each names a triage report tag, a finding number and '
                 'the chosen option. For each, read that owner finding (its Why, Options, Recommend and Edit lines), work '
                 'out the exact edit that carries out the chosen option (use the report\'s Edit line when it already '
                 'matches that option), and apply it with the same file and ripple rules. Change only what the option '
                 'needs. If the option cannot be carried out within the files that finding names, skip it and say why.\n'
                 + '\n'.join('- ' + d for d in dec_lines) + '\n')
    prompt = FIX_PROMPT.format(wt=wt, out=out.relative_to(wt), scope=scope, owner=owner,
                               reports=', '.join(str((scratch / r).relative_to(wt)) for r in reports))
    if not owner_only:
        (HERE / 'decs').mkdir(exist_ok=True)
        (HERE / 'decs' / source).write_text(str(len(dec_lines)), encoding='utf-8')
    last = HERE / 'last' / ('%s.txt' % tag)
    last.parent.mkdir(exist_ok=True)
    while not resume:
        p = subprocess.run([codex(), 'exec', '-s', 'workspace-write', '-C', str(wt), '-c', 'model="%s"' % MODEL,
                            '-c', 'model_reasoning_effort="%s"' % EFFORT, '-c', 'mcp_servers.node_repl.enabled=false',
                            '-c', 'mcp_servers.cua_repl={command="cmd",enabled=false}',
                            '-o', str(last), '-'],
                           input=prompt, capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=wt,
                           timeout=3 * 3600, env=small_tmp_env())
        o = (p.stdout or '') + (p.stderr or '')
        if any(w in o.lower() for w in LIMIT_WORDS) and not out.exists():
            log('line %s: usage limit, waiting 30 minutes' % tag)
            time.sleep(1800)
            try:
                os.utime(HERE / 'claims' / tag)
            except OSError:
                pass
            continue
        break
    rep = REPORTS / out.name
    body = out.read_text(encoding='utf-8-sig', errors='replace') if out.exists() else ''
    status = 'DONE?'
    for s_ in ('DONE', 'BLOCKED', 'DENIED'):
        if body.lstrip().upper().replace('*', '').startswith('STATUS: ' + s_):
            status = s_
    if not out.exists():
        log('line %s: no fix output' % tag)
        return 'FAILED'
    if resume and status == 'BLOCKED':
        status = 'DONE'
        body += ('\n\n(Resumed by the lead: Codex stopped as BLOCKED on a check failure its edit caused; the runner\'s '
                 'gate repair passes below handle it.)\n')
    # guard: revert anything outside the allowed files or on a forbidden path
    allowed = allowed_files(reports, align=True, owner=decided)
    home = frame_home(source)
    if home:                                     # a frame fix stays inside its course folder (Codex math frames run)
        allowed = {f for f in allowed if f.startswith(home)}
    changed = [ln[3:].strip().strip('"') for ln in git(wt, 'status', '--porcelain').stdout.splitlines()]
    changed = [c for c in changed if not c.startswith('_scratch/')]
    reverted = []
    for c in changed:
        if c not in allowed or FORBIDDEN.search(c):
            reverted.append(c)
            if git(wt, 'checkout', '--', c).returncode:
                try:
                    (wt / c).unlink()
                except OSError:
                    pass
    kept = [c for c in changed if c not in reverted]
    extra = '\n\n## Runner\n- Branch: %s\n- Changed files kept: %d\n- Reverted (outside the allowed files or forbidden): %s\n' % (
        branch, len(kept), ', '.join(reverted) or 'none')
    if not kept or status != 'DONE':
        rep.write_text(body + extra + '- No commit (%s).\n' % ('nothing changed' if not kept else status), encoding='utf-8')
        log('line %s: %s, %d files kept, no commit' % (tag, status, len(kept)))
        return status if status != 'DONE' else 'NOCHANGE'
    gnew = gate_new_uncommitted(wt, kept)
    for n in (1, 2):
        if not gnew:
            break
        extra += '- Gate repair pass %d for %d new gate line(s)\n' % (n, len(gnew))
        repair_pass(wt, tag, gnew, repair_allowed(wt, kept), n)
        kept = [ln[3:].strip().strip('"') for ln in git(wt, 'status', '--porcelain').stdout.splitlines()
                if not ln[3:].startswith('_scratch/')]
        gnew = gate_new_uncommitted(wt, kept)
    if gnew:
        extra += '- Gate lines still new before push:\n' + ''.join('  - %s\n' % x for x in gnew)
    dc = day_check(wt, kept)
    if dc:
        extra += '- Day checks still failing after the edits (lesson.py check_day):\n' + ''.join('  - %s\n' % x for x in dc)
    git(wt, 'add', '--', *kept, check=True)
    if markers_staged(wt):
        rep.write_text(body + extra + '- No commit: conflict markers in the edited files.\n', encoding='utf-8')
        log('line %s: conflict markers in the edits, no commit' % tag)
        return 'FAILED'
    what = 'align remainder + owner decisions' if owner_only else ('align + owner decisions' if dec_lines else 'align')
    msg = ('Progression fixes (%s) from %s\n\nApplies the %s edits of the triage reports %s, as the fix pool ran them '
           '(%s). Other owner, stale and disagree findings are not applied.%s\n\n'
           'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n'
           % (what, source, what, ', '.join(reports), tag,
              ('\n\nDecisions applied:\n' + '\n'.join(dec_lines)) if dec_lines else ''))
    git(wt, 'commit', '-q', '-m', msg, check=True)
    ok_m, note_m = merge_main(wt)
    if not ok_m:
        extra += '- Merge of the newest origin/main: conflict, left for the lead (%s).\n' % note_m
    elif note_m:
        extra += '- %s\n' % note_m
    push = git(wt, 'push', '-q', 'origin', 'HEAD:refs/heads/%s' % branch, '--force')
    if push.returncode:
        extra += '- Push failed: %s\n' % push.stderr.strip()[:300]
        rep.write_text(body + extra, encoding='utf-8')
        log('line %s: push failed' % tag)
        return 'FAILED'
    code, url = gh('pr', 'list', '--head', branch, '--state', 'open', '--json', 'url', '--jq', '.[0].url', cwd=wt)
    if not url.startswith('http'):
        pr_body = ATTR + ('Applies the **%s** findings of %s (triage of the progression or plan read %s), run by the '
                          'Codex fix pool as line %s.\n\nOther owner findings, and stale and disagree findings, are not '
                          'in this pull request.%s\n\nFix report: `_scratch/codex-night/reports/%s` on the PC. Files '
                          'changed: %d. Reverted by the runner: %s.\n\n'
                          '\U0001F916 Generated with [Claude Code](https://claude.com/claude-code)\n'
                          % (what, ', '.join(reports), source, tag,
                             ('\n\nOwner items applied (decided by Claude under Lemay\'s delegation, 2026-12-02):\n' + '\n'.join('- ' + d for d in dec_lines)) if dec_lines else '',
                             rep.name, len(kept), ', '.join(reverted) or 'none'))
        nodes = read_nodes(reports)
        if nodes:
            pr_body += '\n<!-- nodes: %s -->\n' % ', '.join(nodes)
        code, url = gh('pr', 'create', '--base', 'main', '--head', branch, '--title',
                       'Progression fixes (%s): %s' % (what, source), '--body', pr_body, cwd=wt)
        url = (re.findall(r'https://github\.com/\S+/pull/\d+', url) or [url])[-1]
        if url.startswith('http'):
            gh('pr', 'edit', url, '--add-assignee', 'LochLogic', cwd=wt)
    code2, out2 = gh('pr', 'merge', branch, '--auto', '--merge', cwd=wt)
    extra += '- Pull request: %s\n- Auto-merge: %s\n' % (url, 'on' if code2 == 0 else 'held: ' + out2[:200])
    rep.write_text(body + extra, encoding='utf-8')
    with open(HERE / 'fix-prs.txt', 'a', encoding='utf-8') as f:
        f.write('%s %s %s %s\n' % (tag, source, url, ' '.join(reports)))
    log('line %s: %s, %d files, PR %s' % (tag, status, len(kept), url))
    return 'DONE'


# ------------------------------------------------------------------ merged PRs -> pending re-reads

def sweep_merged():
    f = HERE / 'fix-prs.txt'
    if not f.exists():
        return
    pend = HERE / 'rereads-pending.txt'
    seen = set(pend.read_text(encoding='utf-8').split()) if pend.exists() else set()
    prog = [ln for ln in (HERE / 'progression-reads.txt').read_text(encoding='utf-8-sig').splitlines()
            if ln.strip() and not ln.lstrip().startswith('#')]
    for ln in f.read_text(encoding='utf-8').splitlines():
        parts = ln.split()
        if len(parts) < 3 or not parts[2].startswith('http') or parts[2] in seen:
            continue
        code, state = gh('pr', 'view', parts[2], '--json', 'state', '--jq', '.state', cwd=ROOT)
        if state.strip() != 'MERGED':
            continue
        lines = []
        for r in parts[3:]:
            src = r.split('-triage-', 1)[1][:-3]
            m = re.match(r'v(\d+)-', src)
            if m and int(m.group(1)) <= len(prog):
                lines.append(prog[int(m.group(1)) - 1].strip())
            else:
                lines.append('# re-read %s' % src)
        with open(pend, 'a', encoding='utf-8') as g:
            g.write('%s %s  ->  %s\n' % (parts[2], parts[0], ' ; '.join(sorted(set(lines)))))
        log('%s merged; re-read pending: %s' % (parts[2], ' ; '.join(sorted(set(lines)))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--k', type=int, default=0, help='worker number (its worktree); set by --workers')
    a = ap.parse_args()
    if a.workers > 1:
        procs = [subprocess.Popen([PY, '-X', 'utf8', __file__, '--k', str(i)], cwd=ROOT) for i in range(1, a.workers + 1)]
        for p in procs:
            p.wait()
        return
    k = a.k or 1
    for d in (REPORTS, HERE / 'claims', HERE / 'done'):
        d.mkdir(parents=True, exist_ok=True)
    while True:
        if (HERE / 'STOP-FIX').exists() or (HERE / 'STOP').exists() or (HERE / 'STOPPED.txt').exists():
            log('STOP found; ending')
            return
        if k == 1:
            try:
                sweep_merged()
            except Exception as e:
                log('sweep error: %r' % e)
        if k == 1:
            try:
                refresh_open_prs()
            except Exception as e:
                log('refresh error: %r' % e)
        queue = sorted(load_queue(), key=lambda q: q[1][0] != 'repair')   # gate repairs first
        pick = next(((t, r) for t, r in queue if not (HERE / 'done' / t).exists() and claim(t)), None)
        if pick is None:
            f = HERE / 'fix-prs.txt'
            open_prs = [ln.split()[2] for ln in f.read_text(encoding='utf-8').splitlines()
                        if len(ln.split()) > 2] if f.exists() else []
            pend = HERE / 'rereads-pending.txt'
            merged = pend.read_text(encoding='utf-8') if pend.exists() else ''
            if any(u not in merged for u in open_prs):
                time.sleep(300)                  # PRs still open: owner-decision lines may follow their merge
                continue
            break
        tag, row = pick
        log('line %s of %d: fix %s (%s) in S:\\CurioClass-fix-%d' % (tag, len(queue), row[1], ' '.join(row[2:]), k))
        try:
            status = run_repair(tag, row, k) if row[0] == 'repair' else run_fix(tag, row, k)
        except subprocess.TimeoutExpired:
            status = 'FAILED'
            log('line %s: timed out' % tag)
        except Exception as e:
            status = 'FAILED'
            log('line %s: error %r' % (tag, e))
        log('line %s: %s' % (tag, status))
        if status == 'DENIED':
            (HERE / 'STOP-FIX').write_text('line %s: DENIED\n' % tag, encoding='utf-8')
            return
        if status != 'FAILED':
            (HERE / 'done' / tag).write_text(status + '\n', encoding='utf-8')
    log('no free fix lines left')


if __name__ == '__main__':
    main()
