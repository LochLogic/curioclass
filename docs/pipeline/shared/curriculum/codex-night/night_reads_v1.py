r"""Overnight blind key reads with Codex, one fresh Codex session per queue line. Writes only under _scratch\.

Put this file and queue.txt in S:\CurioClass\_scratch\codex-night\ and run from S:\CurioClass:

    python -X utf8 _scratch\codex-night\night_reads.py

Each line of queue.txt is "<course> <unit> <id,id,...>" (at most 40 items, whole sections where they fit).
For each line it starts a NEW `codex exec` session (so no reader carries keys from one run into the next), which packs a
blind run, answers, reveals and writes one report to _scratch\codex-night\reports\. No git, no tracked edits, no close.

Resumable: done.txt lists finished lines; run it again and it carries on. A usage limit waits 30 minutes and retries.
It stops on its own (STOPPED.txt says why) only when a reader reports DENIED. EXPOSED (a page showed an answer before
reveal; card notes do this) is logged in exposed.txt and the next line runs, as does any other failure. Create _scratch\codex-night\STOP to end it after the current line.
"""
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
- If a command is refused or denied, do not work around it: write the report with STATUS: DENIED and the exact command,
  then stop.

Steps:
1. Run: python -X utf8 scripts/keyread.py pack {course} {unit} --ids {ids}
   It prints a run name and its folder _scratch\keyread\<run>\.
2. Read packet.md in that folder. For another page it lists, use:
   python -X utf8 scripts/keyread.py view <run> <page> --for <item ids or none>
3. Solve every item yourself, as the student (or, for a teacher-judged item, the teacher) would, from only what the
   packet and view show. Fill answers.csv in the run folder: answer and method for every item. If you cannot solve one,
   write what is missing.
4. Only after every row is filled, run: python -X utf8 scripts/keyread.py reveal <run>, then read reveal.md. You may
   now open the keys and the items.csv rows of these items.
5. Write the report to {report}, in this shape:
   STATUS: DONE   (or EXPOSED if a page showed you any answer before reveal, or DENIED as above). If a page
   showed an answer, keep going: finish every item, and name each exposed item and the file and line that showed it.
   Run: <run name>
   Course: {course}  Unit: {unit}
   Opened before reveal: every file and view, in order
   | item | my answer | key | PASS or FAIL | why |
   Blocking faults: for each FAIL, the file, the line and the exact replacement wording. FAIL means the key is wrong,
   a right answer or method would be marked wrong, the task is unclear or gives the answer away, or a word or number
   is beyond the grade.
   Small faults: wording only.
   Held back: any page under "held back" in reveal.md that a student would actually hold.
   Not checked: what you did not check.
No em dashes. Write "Curio Class" in full. When the report is written, stop.
"""


def log(s):
    line = '%s %s' % (time.strftime('%Y-%m-%d %H:%M:%S'), s)
    print(line, flush=True)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(line + '\n')


def codex():
    exe = shutil.which('codex.cmd') or shutil.which('codex')
    if not exe:
        sys.exit('codex is not on PATH')
    return exe


def run_one(n, course, unit, ids):
    report = REPORTS / ('%03d-%s-u%s.md' % (n, course, unit))
    if report.exists():
        report.unlink()                      # a half-finished earlier try; the reader starts over
    prompt = PROMPT.format(root=ROOT, course=course, unit=unit, ids=ids, report=report.relative_to(ROOT))
    last = HERE / 'last' / ('%03d.txt' % n)
    last.parent.mkdir(exist_ok=True)
    while True:
        p = subprocess.run([codex(), 'exec', '-s', 'workspace-write', '-C', str(ROOT), '-c', 'model="%s"' % MODEL,
                            '-c', 'model_reasoning_effort="%s"' % EFFORT, '-o', str(last), '-'],
                           input=prompt, capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=ROOT,
                           timeout=3 * 3600)
        out = (p.stdout or '') + (p.stderr or '')
        if any(w in out.lower() for w in LIMIT_WORDS) and not report.exists():
            log('line %d: usage limit, waiting 30 minutes' % n)
            time.sleep(1800)
            continue
        break
    if not report.exists():
        log('line %d: no report (exit %s); moving on. Tail: %s' % (n, p.returncode, out.strip()[-300:].replace('\n', ' ')))
        return 'FAILED'
    head = report.read_text(encoding='utf-8', errors='replace').lstrip()[:200].upper()
    for s in ('EXPOSED', 'DENIED', 'DONE'):
        if head.startswith('STATUS: ' + s):
            return s
    return 'DONE?'


def main():
    REPORTS.mkdir(parents=True, exist_ok=True)
    queue = [ln.split() for ln in (HERE / 'queue.txt').read_text(encoding='utf-8').splitlines() if ln.strip()]
    done_f = HERE / 'done.txt'
    done = set(done_f.read_text(encoding='utf-8').split()) if done_f.exists() else set()
    for n, (course, unit, ids) in enumerate(queue, 1):
        if str(n) in done:
            continue
        if (HERE / 'STOP').exists():
            log('STOP file found; ending')
            return
        log('line %d of %d: %s unit %s, %d items' % (n, len(queue), course, unit, len(ids.split(','))))
        try:
            status = run_one(n, course, unit, ids)
        except subprocess.TimeoutExpired:
            status = 'FAILED'
            log('line %d: timed out after 3 hours; moving on' % n)
        log('line %d: %s' % (n, status))
        if status == 'EXPOSED':
            with open(HERE / 'exposed.txt', 'a', encoding='utf-8') as f:
                f.write('%d %s %s\n' % (n, course, unit))
        if status == 'DENIED':
            (HERE / 'STOPPED.txt').write_text('line %d (%s unit %s): %s. See reports\\.\n' % (n, course, unit, status),
                                              encoding='utf-8')
            log('stopping: %s' % status)
            return
        if status != 'FAILED':
            with open(done_f, 'a', encoding='utf-8') as f:
                f.write('%d\n' % n)
    log('queue finished')


if __name__ == '__main__':
    main()
