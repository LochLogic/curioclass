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
EXPOSED (the reader saw adult text that gives or narrows an answer before reveal; v5, 2026-12-01) is logged in exposed.txt and the next line runs.
BLOCKED (pack refused, or a report judged no item) is logged in blocked.txt; it is marked done\NNN with BLOCKED, so
delete that file to run the line again once the cause is fixed.
Plan reads (v3, 2026-12-01, later.csv L182): golive-reads.txt and plan-reads.txt hold read-stamp lines from
`scripts/stamp.py queue` ("prog <subject> <grade>", "scope <course>", "unit <course> <n>", "days <course> <a>-<b>").
Each gets a fresh Codex plan reader (PLAN_PROMPT). The runner records the hash of every file the line covers before
the read (`stamp.py line`), checks them again after it (a change spoils the run: SPOILED, retried later) and writes
them at the foot of the report. A report with STATUS: PASS is stamped by the lead with `stamp.py accept`, which
refuses it if a file has changed since. Order: requeue.txt, golive-reads.txt (science K to 3), queue.txt (key reads),
then plan-reads.txt.
Progression reads (v4, 2026-12-01): progression-reads.txt (lines v1, v2, ...) runs right after requeue.txt, ahead of
every other read, since a progression fault ripples into scopes, unit plans and days. Its kinds: "progx <subject>"
(a cross-grade read of the whole subject, PROG_X; advisory, it stamps nothing: its footer is context-hashes, which
`stamp.py accept` refuses) and "prog <subject> <grade>" or "prog <subject> K,1,2" (a grade or grade band, PROG_GRADE;
a PASS stamps each grade's node). prog lines left in golive-reads.txt and plan-reads.txt are skipped (their numbers
stay put). --only progression starts instances that take only progression lines; --only other, every line but those.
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
- Run every command directly in the shell, one simple command at a time. Never run one from inside a Python script
  or another program (no subprocess): the sandbox does not allow that.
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
   EXPOSED means that before reveal you saw adult-only text that gives an item's answer or narrows it, or says what
   is scored: a key, a sample or model answer, a look-for, a scoring line, or a note that names the answer (for
   example a locator that quotes the words to copy or names the theme). Then keep going: finish every item, and name
   each exposed item, the file and line, and what it gave away.
   Adult text that gives no answer is not EXPOSED: printing, cutting, release, schedule or reservation directions,
   credits, a passage locator that only says where or how a passage is read, a blank adult form or checklist, or a
   teacher record line that only names what to record. Text that describes what the child sees, hears or is handed
   (a read-aloud script, a performance the child hears) is the child's evidence, not exposure. List all such lines
   under "Adult text seen (no answer)" and keep STATUS: DONE.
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
   Adult text seen (no answer): each file and line, or "none".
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
- Run ledger.py and every other project script directly in the shell, one simple command at a time. Never start
  one from a Python script or another program (no subprocess): the sandbox does not allow that.
- If the sandbox or the system refuses a command (a permission or access error), do not work around it: write the
  report with STATUS: DENIED, the exact command and error, then stop.

What you read: {what}
Files under read (every one of them, in full): {files}

{checks}

{severity}
{tail}"""

GEN_SEVERITY = r"""Severity: FIRM only for a hard fault: unsafe; wrong content or a wrong key (a right answer marked wrong, or a wrong one
credited); a key or scored answer printed on something the child holds; a part that cannot run in its minutes (show the
arithmetic); a claim the ledger or a source does not support; two of our files that contradict each other; or a gap or
overlap that breaks the grade ladder. An exit or check that measures a different skill than its goal names is FIRM only
when no reasonable reading of it fits the goal.
SOFT = everything else: an exit or item that could be stronger, could be passed by pointing or choosing (normal for
kindergarten to grade 2), a better case or wording, more evidence, tighter timing that still fits. When unsure, SOFT.
List the FIRM rows first. Keep SOFT rows to the ten most useful."""
PLAN_TAIL = r"""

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

# Progression reads (v4, 2026-12-01). A progression is the top of the plan hierarchy: scopes, unit plans and days are
# built from its rows, so a fault here ripples down. Two reads: PROG_GRADE per grade or band (stamps), PROG_X per subject
# across every grade (advisory). Columns: strand,grade,skill_id,standard,assumes,hands_on,model_in,model_out,words,
# cross_subject,notes ("; " lists; "~CODE" = contributes to a standard another row owns).
PROG_CONTEXT = r"""Before judging, read once, in this order:
- The subject lens docs/agents/lenses/{lens}.md (work its progression-layer checklist), and the subject's bar where
  one exists (math: docs/RUBRIC-MATH-K8.md or docs/RUBRIC-MATH-HS.md; ELA: docs/RUBRIC-ELA.md; science:
  docs/RUBRIC-SCIENCE.md; social studies: section 1 of docs/ADOPTION-BAR-SUBJECTS.md and
  docs/courses/social-studies/STANDARD.md).
- The notes beside the progression: {notes}. An `-excluded.csv` row is a standard left out on purpose, with its reason;
  an `-edges.md` file holds the subject's placement calls and sensitive-ground rules.
- The official standards: the subject's list under data/standards/ (ngss-pes.txt, ccss-math-standards.txt,
  ccss-ela-standards-full.txt, c3-indicators.txt and ma-hss-2018.txt, casel-5.txt, aasl-2018.txt, csta-2026-ids.txt,
  ncas-performance-standards.txt, nhes-2024.txt, shape-pe-2024.txt, wida-2020.txt, cte-career-clusters-2024.txt,
  spanish-strands.txt, and the others there). Coverage checks count against these lists; no network is needed.
- Run `python -X utf8 scripts/progression.py check {files_arg}` (read-only) and report every line it prints that names
  the grades under read. The gate settles what it checks (ids unique, assumes resolve); spend your read on what it
  cannot.
- The courses built on these rows: data/plans/course-list.csv, whose `rows` column says which progression rows each
  course teaches. For each such course that exists under docs/courses/<course>/: frame.md, scope-and-sequence.md and
  DEFAULTS.md in full, and the unit plans sNN.md far enough to see which skill ids each unit places and any boundary
  or safety rule it states. Also any docs/reviews/safety-<course>-*.md. A course with no folder yet is fine: say so.
Do not open earlier reviews of this progression (docs/reviews/progression-*) until your findings are written; then you
may open the newest one to mark which of your findings repeat a finding it says was fixed (REPEAT yes)."""

PROG_GRADE = r"""This is a read of the {subject} progression, grade {grades} rows (the rows under read). Read in full the
rows of the grade just below and just above as context, and follow any `assumes` or `hands_on` chain to whatever grade
it reaches.

""" + PROG_CONTEXT + r"""

Then check every row under read, one at a time, and the grade(s) as a whole:
1. Standards. Each `standard` code exists, belongs to this grade (or the row's notes say why it is placed here), and the
   row teaches what that standard asks: all of it, or a `~` part with the rest owned by a named row. List every
   standard of this grade in the official set that no row owns and that no excluded row explains.
2. Prerequisites. Each `assumes` names a skill a lower grade (or an earlier row of this grade, in a stated order) owns,
   and it is the real prerequisite, not just an earlier topic. A skill the row plainly needs that no lower grade
   teaches is a gap. Each `hands_on` is picked up by a row of the next grade.
3. Ladder. Nothing a lower grade owns is taught here again as new; nothing here is a grade or more beyond what this
   grade can reach, or below it; nothing the next grade assumes from this grade is missing.
4. Content. Every fact, example, model, number and word meaning in the row and its notes is correct; boundaries
   ("only ...", "not yet ...") are clear and do not contradict the standard.
5. Age fit. Tasks, materials, reading and writing demand and vocabulary fit the grade (K to 2: spoken and visual, not
   decoded alone).
6. Safety and sensitive ground. Every activity a row names has the teacher note its real hazards need (choking, heat,
   sharp, chemicals, allergens, water, outdoor, eye, body contact), and that note agrees with the course safety pages.
   Sensitive topics follow the lens and edges rules, the same stance as the grades around it, and the rule that a
   student 18 or over makes their own leave-out or consent choice.
7. Downstream agreement. In the courses built on these rows: every row under read is placed once and in an order its
   `assumes` allow; no frame, scope or unit plan contradicts a row's standard, boundary or safety note; no course
   page teaches a skill that no row of this grade owns. Name the course file and line for each.
8. Models, words and leans. `model_in` comes from this grade or a lower one; each `words` entry is used no earlier
   than it is taught; each `cross_subject` lean names a skill the other subject owns at or before this grade.
9. Load. Row count and weight against the neighbouring grades and the course's day count in its frame: can a class
   reach every row in the year?"""

PROG_X = r"""This is a cross-grade read of the whole {subject} progression, every grade, as one ladder. Per-grade
readers check each row; you check what only the whole can show.

""" + PROG_CONTEXT + r"""

Then check, naming skill ids and grades for each finding:
1. Coverage and ownership. Every standard of every grade in the official set is owned exactly once, at the right grade
   against the standard and the base text's own order, or is in an excluded file with a reason. List gaps, double
   owners and misplaced owners.
2. The prerequisite graph. Walk `assumes` and `hands_on` for every strand: no forward reference (assumes a skill taught
   later), no skill assumed two or more grades before it is taught, no handoff that is never picked up, no cycle, no
   strand that stops and starts again without a reason.
3. Vertical story per strand. For each strand, one line per grade of what grows; flag a grade that repeats the one
   before as new, a jump too large for one year, or a step backwards.
4. Models and words through the grades. Each model (`model_in`, `model_out`) and key term follows one thread with no
   gap and one name for one thing; no grade uses a model or term before the grade that introduces it.
5. Stance through the grades. Sensitive and hard topics, and safety rules for recurring activities, take the same
   stance at every grade, fitted to age; nothing taught early has to be unlearned later.
6. Load curve. A table of rows per grade per strand; name any grade far above or below its neighbours.
7. Downstream. Across every course built on these rows: each grade's rows sit in the course of that grade, none is
   placed in two courses as new, and no frame or scope disagrees with which grade owns a skill.

Write the per-strand story (check 3) and the load table (check 6) as short sections after the findings table."""

PROG_SEVERITY = r"""Severity (a progression fault ripples into every scope, unit plan and day below it, so name the ripple):
FIRM only for a hard fault: a standard of a grade owned by no row and not excluded with a reason; a standard owned at
the wrong grade, or owned twice as new; an `assumes` that points at a skill taught later or nowhere, or a needed
prerequisite no lower grade teaches; a row that teaches as new what a lower grade owns; wrong content (a false fact,
a wrong example or model, a standard code that does not match what the row teaches); unsafe (a named activity with a
real hazard and no teacher note, or a note that conflicts with a course safety page); a sensitive-ground stance that
breaks the lens or edges rules; a row a grade-level class plainly cannot reach; or a progression row and a course page
(frame, scope, unit plan) that contradict each other.
SOFT = everything else: clearer wording, a better boundary, richer notes, a better example, a lean worth adding,
balance between grades that still fits. When unsure, SOFT.
List the FIRM rows first. Keep SOFT rows to the fifteen most useful."""

PROG_TAIL = r"""
Write the report to {report}, in this shape:
   STATUS: PASS   (no FIRM finding), STATUS: FAIL (at least one FIRM finding), or BLOCKED or DENIED.
   The first line of the file must be exactly that line.
   Line: {line}
   Read: one line per file you read: the file and a one-sentence verdict.
   Verdict: two to four sentences on the rows under read as a whole.
   | file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix (row, column, new value) | ripple |
   (most serious first; ripple = the course files a fix would also change, by path, or "none"; REPEAT yes when an
   earlier review said this was fixed)
   For the owner: any finding whose fix changes what a grade teaches (moves, adds or drops a skill or standard), so the
   owner can decide it before any progression is changed.
   Counts: FIRM and SOFT, by kind.
   Not checked: what you did not check.
No em dashes. Write "Curio Class" in full. Edit no file but the report. When the report is written, stop.
"""

PROG_LENS = {'english-language-arts': 'ela', 'health-and-pe': 'health.md and docs/agents/lenses/physical-education',
             'social-and-emotional-learning': 'sel', 'english-language-development': 'eld',
             'library-and-research-skills': 'library', 'career-and-technical-education': 'career-education',
             'world-languages': 'world-languages', 'arts-and-music': 'arts'}

PLAN_CHECKS = {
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


def prog_prompt(row, line, report, before, files):
    subj = row[1]
    stems = [Path(f).stem for f in files]
    notes = ', '.join('data/progressions/%s%s' % (st, x) for st in stems for x in ('-edges.md', '-excluded.csv')
                      if (ROOT / 'data' / 'progressions' / (st + x)).exists()) or 'none beside it'
    lens = PROG_LENS.get(subj, subj)
    ctx = dict(lens=lens, notes=notes, files_arg=' '.join(stems), subject=subj,
               grades='all' if row[0] == 'progx' else row[2].replace(',', ', '))
    checks = (PROG_X if row[0] == 'progx' else PROG_GRADE).format(**ctx)
    tail = PROG_TAIL.format(report=report.relative_to(ROOT), line=line)
    return PLAN_PROMPT.format(root=ROOT, report=report.relative_to(ROOT), line=line,
                              what=('every grade of ' if row[0] == 'progx' else '') + before['what'],
                              files=', '.join(files), checks=checks, severity=PROG_SEVERITY, tail=tail)


def run_plan(n, row):
    line = ' '.join(row)
    report = REPORTS / ('%s-%s.md' % (tag(n), '-'.join(row).replace('/', '-').replace(',', '')))
    if report.exists():
        report.unlink()
    cross = row[0] == 'progx'                    # advisory: hashes the whole subject, stamps nothing
    hline = 'prog %s all' % row[1] if cross else line
    try:
        before = stamp_line(hline)
    except RuntimeError as e:
        log('line %s: stamp.py line refused: %s' % (n, e))
        return 'BLOCKED'
    files = sorted({f.split('#')[0] for v in before['nodes'].values() for f in v})
    if row[0] in ('prog', 'progx'):
        prompt = prog_prompt(row, line, report, before, files)
    else:
        prompt = PLAN_PROMPT.format(root=ROOT, report=report.relative_to(ROOT), line=line, what=before['what'],
                                    files=', '.join(files), checks=PLAN_CHECKS[row[0]], severity=GEN_SEVERITY,
                                    tail=PLAN_TAIL.format(report=report.relative_to(ROOT), line=line))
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
    if stamp_line(hline)['nodes'] != before['nodes']:
        log('line %s: a file changed during the read; spoiled, will run again' % n)
        report.rename(report.with_suffix('.spoiled.md'))
        return 'FAILED'
    with open(report, 'a', encoding='utf-8') as f:            # what stamp.py accept checks and stamps
        f.write('\n<!-- %s %s -->\n' % ('context-hashes' if cross else 'read-hashes', json.dumps(before['nodes'], sort_keys=True)))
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
    ap.add_argument('--only', choices=('progression', 'other'),
                    help='progression: take only progression-reads.txt lines; other: take every line but those')
    a = ap.parse_args()
    if a.workers > 1:
        extra = ['--only', a.only] if a.only else []
        procs = [subprocess.Popen([sys.executable, '-X', 'utf8', __file__] + extra, cwd=ROOT) for _ in range(a.workers)]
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
        files = (('r', 'requeue.txt'), ('v', 'progression-reads.txt'), ('g', 'golive-reads.txt'), ('', 'queue.txt'),
                 ('p', 'plan-reads.txt'))
        if a.only == 'progression':
            files = files[1:2]
        elif a.only == 'other':
            files = files[:1] + files[2:]
        for prefix, name in files:
            f = HERE / name
            if f.exists():
                rows = [ln.split() for ln in f.read_text(encoding='utf-8-sig').splitlines()
                        if ln.strip() and not ln.lstrip().startswith('#')]
                # prog lines in the go-live and plan files now run from progression-reads.txt (v4); skip them but keep
                # every other line's number
                lines += [('%s%d' % (prefix, i), r) for i, r in enumerate(rows, 1)
                          if not (prefix in 'gp' and prefix and r[0] == 'prog')]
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
        plan = n[0] in 'gpv' or row[0] in ('scope', 'unit', 'days')   # a plan re-read may sit in requeue.txt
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
