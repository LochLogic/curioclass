r"""Overnight blind key reads with Codex, one fresh Codex session per queue line. Writes only under _scratch\.

Put this file and queue.txt in S:\CurioClass\_scratch\codex-night\ and run from S:\CurioClass:

    python -X utf8 _scratch\codex-night\night_reads.py

Each line of queue.txt is "<course> <unit> <id,id,...>" (at most 40 items, whole sections where they fit).
For each line it starts a NEW `codex exec` session (so no reader carries keys from one run into the next), which packs a
blind run, answers, reveals and writes one report to _scratch\codex-night\reports\. No git, no tracked edits, no close.

Parallel: start it in several terminals at once (or pass --workers N to start N in one). Each instance claims the next
free line by creating claims\NNN (an atomic mkdir), so no two instances take the same line. A finished line writes
done\NNN. Lines in the old done.txt count as done too. A claim with no done mark after 4 hours is stale and is retaken.

A usage limit waits 30 minutes and retries. Only a real DENIED (the sandbox or OS refused a command) stops every
instance (STOPPED.txt says why). A keyread refusal such as "not shown until reveal" is normal and is not a denial.
EXPOSED (the reader saw teacher-only text before reveal) is logged in exposed.txt and the next line runs.
BLOCKED (pack refused, or a report judged no item) is logged in blocked.txt; it is marked done\NNN with BLOCKED, so
delete that file to run the line again once the cause is fixed.
Plan reads (v3, 2026-12-01, later.csv L182): golive-reads.txt and plan-reads.txt hold read-stamp lines from
`scripts/stamp.py queue` ("prog <subject> <grade>", "scope <course>", "unit <course> <n>", "days <course> <a>-<b>").
Each gets a fresh Codex plan reader (PLAN_PROMPT). The runner records the hash of every file the line covers before
the read (`stamp.py line`), checks them again after it (a change spoils the run: SPOILED, retried later) and writes
them at the foot of the report. A report with STATUS: PASS is stamped by the lead with `stamp.py accept`, which
refuses it if a file has changed since. Order: requeue.txt, golive-reads.txt (science K to 3), queue.txt (key reads),
then plan-reads.txt.
Create _scratch\codex-night\STOP to end every instance after its current line. Do not pull or change the
checkout while instances run: a page that changes mid-run spoils that run.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path.cwd()
HERE = ROOT / '_scratch' / 'codex-night'
REPORTS = HERE / 'reports'
LOG = HERE / 'run.log'
# Model per job (scripts/section_run.py MODELS, Cory 2026-11-26): no key-read entry there, so reads use the checking
# models' setting (prep and crefine): gpt-6.2-astra at xhigh. Change these two lines to switch.
MODEL, EFFORT = 'gpt-6.2-astra', 'xhigh'
LIMIT_WORDS = ('usage limit', 'rate limit', 'rate_limit', 'quota', 'try again at')

PROMPT = r"""You are a blind answer-key reader for Curio Class, working in {root}. Assume the folder is current.

Rules, all of them hard:
- Never run git. Never edit, create or delete any file except inside _scratch\keyread\<your run>\ and your report file
  {report}.
- Never run keyread close, record, settle or accept.
- Before reveal, never open items.csv, wrongs.csv, any file whose name contains "key", anything under docs\, data\,
  Gemini\, .claude\, build\, or any folder under _scratch\ other than your own run folder. Never open another report in
  _scratch\codex-night\reports\.
- Before reveal, open a page under courses\ only through keyread view, never by reading the file directly, listing
  it, or searching the folder. Do not search the repository at all.
- keyread itself refuses some pages (for example "keyread: not shown until reveal: the page may print an answer", or
  "not shown: another course"). That is normal, not a denial: do not try another way to see that page. Note the
  command and message under "Refused by keyread", solve the items from what you have (or say what is missing), and
  carry on. After reveal, check each held-back page: would a student actually hold it?
- Only if the sandbox or the system refuses a command (a permission or access error, not a keyread message), do not
  work around it: write the report with STATUS: DENIED and the exact command and error, then stop.

Steps:
1. Run: python -X utf8 scripts/keyread.py pack {course} {unit} --ids {ids}
   It prints a run name and its folder _scratch\keyread\<run>\.
   If pack refuses (it prints a line starting "keyread:" and makes no run), write the report with first line
   STATUS: BLOCKED, then the exact command and keyread's message, and stop. Do not try other ids or another way.
2. Read packet.md in that folder. For another page it lists, use:
   python -X utf8 scripts/keyread.py view <run> <page> --for <item ids or none>
3. Solve every item yourself, as the student (or, for a teacher-judged item, the teacher) would, from only what the
   packet and view show. Fill answers.csv in the run folder: answer and method for every item. If you cannot solve one,
   write what is missing.
4. Only after every row is filled, run: python -X utf8 scripts/keyread.py reveal <run>, then read reveal.md. You may
   now open the keys and the items.csv rows of these items.
5. Write the report to {report}, in this shape:
   STATUS: DONE   (or EXPOSED, BLOCKED or DENIED as above). The first line of the file must be exactly that line.
   EXPOSED means you saw text a student would never see (a key, a teacher note, a scoring line) before reveal. Then
   keep going: finish every item, and name each exposed item and the file and line that showed it.
   A cue or answer on something the child is given or hears (a card, a stem, a sibling question, a student page) is
   not EXPOSED: it is a FAIL of that item ("gives the answer away"), with the file and line, in the table below.
   Run: <run name>
   Course: {course}  Unit: {unit}
   Opened before reveal: every file and view, in order
   | item | my answer | key | PASS or FAIL | why |
   Blocking faults: for each FAIL, the file, the line and the exact replacement wording. FAIL means the key is wrong,
   a right answer or method would be marked wrong, the task is unclear or gives the answer away, or a word or number
   is beyond the grade.
   Small faults: wording only.
   Refused by keyread: each refused view, with its message.
   Held back: any page under "held back" in reveal.md that a student would actually hold.
   Not checked: what you did not check.
No em dashes. Write "Curio Class" in full. When the report is written, stop.
"""


def log(s):
    line = '%s %s' % (time.strftime('%Y-%m-%d %H:%M:%S'), s)
    print(line, flush=True)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(line + '\n')


PLAN_PROMPT = r"""You are a fresh plan reader for Curio Class, working in {root}. Assume the folder is current. You did not
write any of this. You find faults; you fix nothing.

Rules, all of them hard:
- Never run git. Never edit, create or delete any file except your report file {report}.
- You may read any file under docs\, data\, courses\ and scripts\ and run read-only commands, such as
  `python -X utf8 scripts/ledger.py show <subject> --before <course> --term "<word>"` (filtered, never whole).
  Never open _scratch\codex-night\reports\ or another reader's report.
- If the sandbox or the system refuses a command (a permission or access error), do not work around it: write the
  report with STATUS: DENIED, the exact command and error, then stop.

What you read: {what}
Files under read (every one of them, in full): {files}

{checks}

Severity: FIRM only for a hard fault: unsafe; wrong content or a wrong key (a right answer marked wrong, or a wrong one
credited); a key or scored answer printed on something the child holds; a part that cannot run in its minutes (show the
arithmetic); a claim the ledger or a source does not support; two of our files that contradict each other; or a gap or
overlap that breaks the grade ladder. An exit or check that measures a different skill than its goal names is FIRM only
when no reasonable reading of it fits the goal.
SOFT = everything else: an exit or item that could be stronger, could be passed by pointing or choosing (normal for
kindergarten to grade 2), a better case or wording, more evidence, tighter timing that still fits. When unsure, SOFT.
List the FIRM rows first. Keep SOFT rows to the ten most useful.

Write the report to {report}, in this shape:
   STATUS: PASS   (no FIRM finding), STATUS: FAIL (at least one FIRM finding), or BLOCKED or DENIED.
   The first line of the file must be exactly that line.
   Line: {line}
   Read: one line per file under read: the file and a one-sentence verdict.
   | file:line | FIRM or SOFT | kind | what is wrong | the exact fix |   (most serious first)
   Counts: FIRM and SOFT.
   Not checked: what you did not check.
No em dashes. Write "Curio Class" in full. When the report is written, stop.
"""

PLAN_CHECKS = {
    'prog': """Check, for this grade's rows only (read the grades just below and above for context): every row is one
clear, teachable skill a grade-level class can reach; `assumes` points at rows a lower grade really owns; nothing the
grade below already owns is taught again as new, and nothing the grade above needs is missing; standards codes match
what the row teaches; words fit the age; safety and sensitive ground follow the subject's notes.""",
    'scope': """Check the course frame and its scope and sequence together: they agree with each other (units, day
counts, checks); every progression row this grade owns is placed once, in a sensible order, and nothing is owned by
another grade; each unit's goal, checks and end-of-unit assessment measure what it teaches; the days fit the school
calendar; review is named as review. Run `python -X utf8 scripts/frame.py check` and `python -X utf8 scripts/sequence.py
check` and report any line that names this course.""",
    'unit': """Read the unit plan, then every section plan of the unit (docs/courses/<course>/u<uu>-*.md) and the course
DEFAULTS.md once, for context. For the unit plan check: one ask per exit and check item; each exit measures the goal
with a new case (no stem, picture or caption gives it away; not passable by elimination; the exit kind matches the
goal's verb); review notes point at real ledger rows; time fits about 30 children; hand-offs have both ends; every
fact has a named source or "source to check"; sensitive ground follows the subject note; as a teacher with no prep
time, the unit can be taught well and is not too much, too thin or out of order.""",
    'days': """For each day, cold, one at a time: read the day file in full, the day before it (the hand-off), its
section plan's `## Day N` block, the course DEFAULTS.md once, the day's rows of data/plans/<course>/days.csv, items.csv
and wrongs.csv, and every shared piece the day's `leans_on` names. Rework every exit and end item key by hand; check
every number, fact and safety claim; check the timing for about 30 children; check rule 4 (no exit reuses a case,
picture or numbers taught in the day, a shared piece or an earlier day) and the shape rule; check the ladder with the
filtered ledger; check that no piece a child holds prints a key; judge as a teacher with no prep time.""",
}


def stamp_line(line):
    """{'nodes': {node: {file: hash}}, 'what': text} from `stamp.py line`, run on this checkout."""
    p = subprocess.run([sys.executable, '-X', 'utf8', 'scripts/stamp.py', 'line', line], capture_output=True, text=True,
                       encoding='utf-8', cwd=ROOT)
    if p.returncode:
        raise RuntimeError((p.stdout + p.stderr).strip()[-300:])
    return json.loads(p.stdout)


def run_plan(n, row):
    line = ' '.join(row)
    report = REPORTS / ('%s-%s.md' % (tag(n), '-'.join(row).replace('/', '-')))
    if report.exists():
        report.unlink()
    try:
        before = stamp_line(line)
    except RuntimeError as e:
        log('line %s: stamp.py line refused: %s' % (n, e))
        return 'BLOCKED'
    files = sorted({f.split('#')[0] for v in before['nodes'].values() for f in v})
    prompt = PLAN_PROMPT.format(root=ROOT, report=report.relative_to(ROOT), line=line, what=before['what'],
                                files=', '.join(files), checks=PLAN_CHECKS[row[0]])
    last = HERE / 'last' / ('%s.txt' % tag(n))
    last.parent.mkdir(exist_ok=True)
    while True:
        p = subprocess.run([codex(), 'exec', '-s', 'workspace-write', '-C', str(ROOT), '-c', 'model="%s"' % MODEL,
                            '-c', 'model_reasoning_effort="%s"' % EFFORT, '-o', str(last), '-'],
                           input=prompt, capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=ROOT,
                           timeout=3 * 3600)
        out = (p.stdout or '') + (p.stderr or '')
        if any(w in out.lower() for w in LIMIT_WORDS) and not report.exists():
            log('line %s: usage limit, waiting 30 minutes' % n)
            time.sleep(1800)
            try:
                os.utime(HERE / 'claims' / tag(n))
            except OSError:
                pass
            continue
        break
    if not report.exists():
        log('line %s: no report (exit %s); moving on. Tail: %s' % (n, p.returncode, out.strip()[-300:].replace('\n', ' ')))
        return 'FAILED'
    if stamp_line(line)['nodes'] != before['nodes']:
        log('line %s: a file changed during the read; spoiled, will run again' % n)
        report.rename(report.with_suffix('.spoiled.md'))
        return 'FAILED'
    with open(report, 'a', encoding='utf-8') as f:            # what stamp.py accept checks and stamps
        f.write('\n<!-- read-hashes %s -->\n' % json.dumps(before['nodes'], sort_keys=True))
    head = report.read_text(encoding='utf-8-sig', errors='replace').lstrip('\ufeff \t\r\n')[:200].upper().replace('*', '')
    for s_ in ('PASS', 'FAIL', 'BLOCKED', 'DENIED'):
        if head.startswith('STATUS: ' + s_):
            return s_
    return 'DONE?'


def codex():
    exe = shutil.which('codex.cmd') or shutil.which('codex')
    if not exe:
        sys.exit('codex is not on PATH')
    return exe


def run_one(n, course, unit, ids):
    report = REPORTS / ('%s-%s-u%s.md' % (tag(n), course, unit))
    if report.exists():
        report.unlink()                      # a half-finished earlier try; the reader starts over
    prompt = PROMPT.format(root=ROOT, course=course, unit=unit, ids=ids, report=report.relative_to(ROOT))
    last = HERE / 'last' / ('%s.txt' % tag(n))
    last.parent.mkdir(exist_ok=True)
    while True:
        p = subprocess.run([codex(), 'exec', '-s', 'workspace-write', '-C', str(ROOT), '-c', 'model="%s"' % MODEL,
                            '-c', 'model_reasoning_effort="%s"' % EFFORT, '-o', str(last), '-'],
                           input=prompt, capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=ROOT,
                           timeout=3 * 3600)
        out = (p.stdout or '') + (p.stderr or '')
        if any(w in out.lower() for w in LIMIT_WORDS) and not report.exists():
            log('line %s: usage limit, waiting 30 minutes' % n)
            time.sleep(1800)
            try:
                os.utime(HERE / 'claims' / tag(n))  # still ours while it waits
            except OSError:
                pass
            continue
        break
    if not report.exists():
        log('line %s: no report (exit %s); moving on. Tail: %s' % (n, p.returncode, out.strip()[-300:].replace('\n', ' ')))
        return 'FAILED'
    head = report.read_text(encoding='utf-8-sig', errors='replace').lstrip('\ufeff \t\r\n')[:200].upper()
    full = report.read_text(encoding='utf-8-sig', errors='replace')
    rows = re.findall(r'(?im)^\|.*\|\s*\**(PASS|FAIL)\**\s*\|', full)     # a judged row, not the header
    for s in ('BLOCKED', 'EXPOSED', 'DENIED', 'DONE'):
        if head.startswith('STATUS: ' + s) or head.startswith('**STATUS: ' + s) or head.startswith('STATUS: **' + s):
            if s in ('DONE', 'EXPOSED') and not rows:
                return 'BLOCKED'        # no item was judged (for example pack refused): never counts as a read
            return s
    return 'DONE?'


STALE = 4 * 3600


def tag(n):
    return n if n[0].isalpha() else '%03d' % int(n)


def is_done(n, old):
    return (n in old and n[0].isdigit()) or (HERE / 'done' / tag(n)).exists()


def claim(n):
    c = HERE / 'claims' / tag(n)
    try:
        os.mkdir(c)
        return True
    except FileExistsError:
        if time.time() - c.stat().st_mtime > STALE:     # its instance died; take it over
            os.utime(c)
            return True
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--workers', type=int, default=1, help='start this many instances, each in its own process')
    a = ap.parse_args()
    if a.workers > 1:
        procs = [subprocess.Popen([sys.executable, '-X', 'utf8', __file__], cwd=ROOT) for _ in range(a.workers)]
        for p in procs:
            p.wait()
        return
    for d in (REPORTS, HERE / 'claims', HERE / 'done'):
        d.mkdir(parents=True, exist_ok=True)
    done_f = HERE / 'done.txt'
    old = set(done_f.read_text(encoding='utf-8-sig').split()) if done_f.exists() else set()
    me = os.getpid()
    # requeue.txt (re-reads after fixes) runs before queue.txt; its lines are named r1, r2, ... so the numbering of
    # queue.txt never shifts. Both files are read again before every line, so lines appended while instances run are
    # picked up, and a re-read always goes ahead of a new read.
    def load():
        lines = []
        for prefix, name in (('r', 'requeue.txt'), ('g', 'golive-reads.txt'), ('', 'queue.txt'), ('p', 'plan-reads.txt')):
            f = HERE / name
            if f.exists():
                rows = [ln.split() for ln in f.read_text(encoding='utf-8-sig').splitlines()
                        if ln.strip() and not ln.lstrip().startswith('#')]
                lines += [('%s%d' % (prefix, i), r) for i, r in enumerate(rows, 1)]
        return lines

    while True:
        if (HERE / 'STOP').exists() or (HERE / 'STOPPED.txt').exists():
            log('[%d] STOP or STOPPED.txt found; ending' % me)
            return
        queue = load()
        pick = next(((n, r) for n, r in queue if not is_done(n, old) and claim(n)), None)
        if pick is None:
            break
        n, row = pick
        plan = n[0] in 'gp'
        course, unit = (row[1], ' '.join(row[2:]) or '-') if plan else (row[0], row[1])
        if plan:
            log('[%d] line %s of %d: plan read %s' % (me, n, len(queue), ' '.join(row)))
        else:
            log('[%d] line %s of %d: %s unit %s, %d items' % (me, n, len(queue), course, unit, len(row[2].split(','))))
        try:
            status = run_plan(n, row) if plan else run_one(n, course, unit, row[2])
        except subprocess.TimeoutExpired:
            status = 'FAILED'
            log('[%d] line %s: timed out after 3 hours; moving on' % (me, n))
        log('[%d] line %s: %s' % (me, n, status))
        if status == 'FAIL':
            with open(HERE / 'failed.txt', 'a', encoding='utf-8') as f:
                f.write('%s %s\n' % (n, ' '.join(row)))
        if status == 'BLOCKED':
            with open(HERE / 'blocked.txt', 'a', encoding='utf-8') as f:
                f.write('%s %s %s\n' % (n, course, unit))
        if status == 'EXPOSED':
            with open(HERE / 'exposed.txt', 'a', encoding='utf-8') as f:
                f.write('%s %s %s\n' % (n, course, unit))
        if status == 'DENIED':
            (HERE / 'STOPPED.txt').write_text('line %s (%s unit %s): %s. See reports\\.\n' % (n, course, unit, status),
                                              encoding='utf-8')
            log('[%d] stopping: %s' % (me, status))
            return
        if status != 'FAILED':                  # a failed line keeps its claim; it is retried once the claim is stale
            (HERE / 'done' / tag(n)).write_text(status + '\n', encoding='utf-8')
    log('[%d] no free lines left' % me)


if __name__ == '__main__':
    main()
