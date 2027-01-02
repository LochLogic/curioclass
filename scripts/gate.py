"""The one gate command (consolidation 4.G).

    python -X utf8 scripts/gate.py --course <id>     the course's gates; new lines against its stored baseline
    python -X utf8 scripts/gate.py --changed         the gates of every course the uncommitted changes touch, plus
                                                     the shared ones (and the self-tests if a script changed)
    python -X utf8 scripts/gate.py --all [--site]    every gate; --site also builds the site into the run folder
                                                     and runs check_site.py on it
    add --record to a --course run of a committed course to write its failing count to data/plans/debt.csv (the
    lead, at each grade close; 4.L).
    add --baseline to store this run as the scope's baseline (build/gates/base-<scope>/, ignored). A --course run
    stores it by itself whenever the course has nothing uncommitted, refuses --baseline on a changed course, and
    fails (exit 2) on a changed course with no baseline. A --course run prints failing counts by gate and rule and
    only the new lines; add --verbose to list every failing line. A --course run reads the shared gates (and the
    subject's ledger gate) only for lines that name the course, in its counts, its --record and its compare, so
    another course's uncommitted change is never a new line here (later.csv L135).
    add --save <name> to keep the run as build/gates/<name>/ with docs/reviews/consolidation/<name>/summary.csv
    python -X utf8 scripts/gate.py compare <a> <b>   new lines in run b against run a (folder names under build/gates)
    python -X utf8 scripts/gate.py list [--course <id> | --changed | --all]
    python -X utf8 scripts/gate.py plan --base <sha>  the gates a pull request needs: "all", or one gate name per line
    python -X utf8 scripts/gate.py --gates <file>    run the gates the file names (one per line, as `plan` prints them)
    python -X utf8 scripts/gate.py --self-test       check the looked-at-nothing rule on planted outputs

A check that looked at nothing fails (J3, 2026-12-22): after each gate runs, `unread` reads its output. A gate that
printed nothing, that crashed, or whose own count of what it read is short of what is on disk gets a FAIL line, so a
silent pass is never taken for a clean one.

Pull requests (Lemay, 2026-12-03): a change that touches only course homes (courses/<c>/, docs/courses/<c>/,
data/plans/<c>/) and read records (docs/reviews/, data/plans/stamps.csv) runs only the gates that can see it: the
touched courses' own gates, the shared gates, lint over the changed files, the sequence, ledger-files and course
status gates, and the Front Office check unless the change is only day pages and read records. Anything else
(scripts, workflows, progressions, shared data) runs every gate, and so does a push to main, unless the pull request
that made it ran every gate on exactly the same files: then main compares that run (scripts/gate_reuse.py). The chain
lock and the trusted final reads are separate steps of the gate job and always run in full.

Per course: plan.py check, lesson_course.py, unitplan.py check, ledger.py check for its subject, frame.py check, the
index reports (scripts/index.py), publish_check.py (what a reader would see wrong on its published and printed pages:
a missing question, a code, an empty bracket, a broken drawing) and lint (scripts/lint.py) for the course. --all adds ledger.py files, rows.py
check, the marker guard, sequence.py check, the self-tests (the skeletons, rows.py, safe_write.py, ledger.py,
index.py), lesson.py check, front_office.py check, build_db.py --check (the catalogue), check_tools.py, check_safety.py, tool_stages.py check,
tool_record.py check, board.py, course_status.py and
desk_stats.py. board.py and course_status.py rewrite docs/BUILD-BOARD.md and docs/COURSES-STATUS.md; commit or
restore them.

The compare prints, gate by gate, every line that is new (no cap in the stored file), and flags a gate that
disappeared, an exit code that changed and a count of failing lines that rose (a count that fell is reported once).
A new line fails when it is a FAIL line or a lint line; anything else new is shown as a note. The exit code is 1 when
anything fails, so turn.py, the lead, coursegen's gate lines and the consolidation runner all read one answer.
Output lines that only carry timings are dropped before comparing.
"""
import csv
import fnmatch
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / 'build' / 'gates'
REVIEWS = ROOT / 'docs' / 'reviews' / 'consolidation'
PY = [sys.executable, '-X', 'utf8']
NOISE = re.compile(r'\b\d+(\.\d+)?\s*(s|sec|seconds|ms)\b|elapsed|took ', re.I)
FAILING = re.compile(r'\bFAIL\b|^(catalog|never-touch|generated|layout|style) ')
ORPHAN = re.compile(r'\bFAIL orphans: ')
SITE = ['build_site', 'check_site']
SERIAL = {'board', 'course_status', 'desk_stats'}
SELFTESTS = ('vocabulary', 'day_skeleton', 'section_skeleton', 'unit_skeleton', 'rows', 'safe_write', 'ledger', 'index',
             'plan_facts', 'homes', 'stamp', 'chain', 'page_length', 'itemcopy', 'printday', 'keyprep', 'lesson', 'kit', 'credits',
             'skills', 'instruments', 'kit21', 'check_safety', 'gate', 'plan', 'proposals', 'practice_label', 'library_sw',
             'front_office', 'publish_check', 'gate_reuse', 'sync_media', 'tool_share', 'retired',
             'arts_rules')

sys.path.insert(0, str(ROOT / 'scripts'))


def courses():
    """Every course the gate checks: the index's courses plus the pilot (math-4), which the index leaves out
    but the gate keeps checking until the pilot retires."""
    import index
    return index.courses() + sorted(p for p in index.PILOT if (index.DOCS / p).is_dir())


def subject_ledger(course):
    import ledger
    import unit_skeleton as u
    s = u.subject_of(course)
    names = {'ela': 'english-language-arts'}
    for x in (s, names.get(s)):
        if x in ledger.LEDGER_SUBJECTS:
            return x
    return None


def course_gates(c):
    g = [('plan-' + c, ['scripts/plan.py', 'check', c]), ('lesson-' + c, ['scripts/lesson_course.py', c]),
         ('unitplan-' + c, ['scripts/unitplan.py', 'check', c]), ('lint-' + c, ['scripts/lint.py', '--course', c]),
         ('kit21-' + c, ['scripts/kit21.py', 'check', c])]   # only days whose header says kit: 21
    if any((ROOT / 'courses' / c).glob('u*/d[0-9][0-9][0-9].md')):   # what a reader sees on its pages (J1)
        g.append(('publish-' + c, ['scripts/publish_check.py', c]))
    s = subject_ledger(c)
    if s:
        g.append(('ledger-' + s, ['scripts/ledger.py', 'check', s]))
    import printday
    if c in printday.COURSES:      # each item prints on a page of its own day (opt-in per course, 2026-12-08)
        g.append(('printday-' + c, ['scripts/printday.py', 'check', c]))
    import keyprep
    if c in keyprep.COURSES:       # blind-read prep checks (opt-in per course, 2026-12-08)
        g.append(('keyprep-' + c, ['scripts/keyprep.py', 'check', c]))
    import skills
    if c not in skills.SKIP and (skills.PLANS / c / 'items.csv').exists():   # every item names its skill id (L54)
        g.append(('skills-' + c, ['scripts/skills.py', 'check', c]))
    return g


def shared():
    return [('frame', ['scripts/frame.py', 'check']), ('index-reports', ['scripts/index.py', '--reports']),
            ('progress', ['scripts/progress.py', 'check']),               # pages, record and files give one count
            ('rows-check', ['scripts/rows.py', 'check']), ('skel-guard', ['scripts/skel_strip.py', '--guard']),
            ('ids-check', ['scripts/ids.py', 'check']),
            ('retired-check', ['scripts/retired.py', 'check']),          # a retired course id is never used again
            ('progression-arts', ['scripts/progression.py', 'check', 'arts']),   # states, owners and course placements
            ('vocabulary-check', ['scripts/vocabulary.py', 'check']),
            ('keypages-check', ['scripts/keypages.py', 'check']),
            ('example-days', ['scripts/example_days.py', 'check']),       # 12 frozen days publish as they were read
            ('example-faults', ['scripts/example_days.py', 'faults']),
            ('plan-links', ['scripts/plan_facts.py', 'links']),
            ('page-length', ['scripts/page_length.py']),    # report only: pictures that may print long, never FAIL
            ('school-year', ['scripts/school_year.py', 'check']),   # report only: day budget and late leans, never FAIL
            ('instruments', ['scripts/instruments.py', 'check'])]   # tool names against data/instruments.csv (note mode)
    # homes.py check runs inside index-reports (the layout report)


def selftests():
    return [('selftest-' + s, ['scripts/%s.py' % s, '--self-test']) for s in SELFTESTS]


def changed():
    import lint
    return lint.changed()


# A pull request whose every file matches SCOPED runs the scoped gates (pr_plan); RECORDS never reach the Front Office.
SCOPED = re.compile(r'^(?:courses/[a-z0-9-]+/|docs/courses/[a-z0-9-]+/|data/plans/[a-z0-9-]+/|docs/reviews/|'
                    r'data/plans/stamps\.csv$|data/plans/stamps\.d/[^/]+\.csv$|data/progressions/)')
PROG_SUBJECT = {'arts-courses': 'arts', 'health': 'health-pe', 'physical-education': 'health-pe', 'spanish': 'world-languages'}
RECORDS = re.compile(r'^(?:courses/[a-z0-9-]+/|docs/reviews/|data/plans/stamps\.csv$|data/plans/stamps\.d/[^/]+\.csv$)')
SCOPED_GLOBAL = ('lint-changed', 'sequence', 'ledger-files', 'course_status')


def diff_files(base, head='HEAD'):
    out = subprocess.run(['git', 'diff', '--name-only', base, head], cwd=ROOT, capture_output=True, text=True)
    if out.returncode:
        raise SystemExit('gate plan: git diff %s %s failed: %s' % (base, head, out.stderr.strip()))
    return sorted({x.strip() for x in out.stdout.splitlines() if x.strip()})


def course_subject(course):
    with open(ROOT / 'data' / 'plans' / 'course-list.csv', encoding='utf-8', newline='') as f:
        subj = {r['id']: r['subject'] for r in csv.DictReader(f)}
    return subj.get(course)


def prog_subject(path):
    """The course-list subject of a progression file (data/progressions/[parts/]<stem>[-part].csv or .md), or None."""
    name = path.rsplit('/', 1)[-1]
    stems = sorted({p.stem for p in (ROOT / 'data' / 'progressions').glob('*.csv') if not p.stem.endswith('-excluded')},
                   key=len, reverse=True)
    for st in stems:
        if name == st + '.csv' or name.startswith(st + '-') or name.startswith(st + '.'):
            return PROG_SUBJECT.get(st, st)
    return None


def pr_plan(files):
    """None (run every gate) or the gate names a change to these files needs (module docstring, "Pull requests")."""
    import lint
    if not files or any(not SCOPED.match(f) for f in files):
        return None
    touched = lint.courses_of(files)
    if touched - set(courses()):
        return None                      # a course the gate does not know yet (new, renamed): check everything
    for f in files:                      # a progression file: every course of its subject (plan.py reads the rows)
        if f.startswith('data/progressions/'):
            subj = prog_subject(f)
            if not subj:
                return None
            touched |= {c for c in courses() if course_subject(c) == subj}
    names = []
    for c in sorted(touched):
        names += [n for n, _ in course_gates(c)]
    names += [n for n, _ in shared()] + list(SCOPED_GLOBAL)
    if any(not RECORDS.match(f) for f in files):
        names.append('front-office')
    return list(dict.fromkeys(names))


def gates(scope, raw):
    """[(name, args)] for a scope: ('course', id), ('changed', None), ('all', None) or ('names', [gate names])."""
    kind, arg = scope
    if kind == 'names':
        known = dict(gates(('all', None), raw))
        for c in courses():
            known.update(course_gates(c))
        known['lint-changed'] = ['scripts/lint.py', '--changed']
        missing = [n for n in arg if n not in known]
        if missing:
            raise SystemExit('gate: unknown gate(s): %s' % ', '.join(missing))
        return [(n, known[n]) for n in dict.fromkeys(arg)]
    if kind == 'course':
        g = course_gates(arg) + shared()
    elif kind == 'changed':
        import lint
        files = changed()
        g = []
        for c in sorted(lint.courses_of(files) & set(courses())):
            g += course_gates(c)
        g += shared() + [('lint-changed', ['scripts/lint.py', '--changed'])]
        if any(f.startswith('scripts/') and f.endswith('.py') for f in files):
            g += selftests()
    else:
        g = []
        for c in courses():
            g += [x for x in course_gates(c) if not x[0].startswith('lint-')]
        g += shared() + selftests()
        g += [('ledger-files', ['scripts/ledger.py', 'files']), ('sequence', ['scripts/sequence.py', 'check']),
              ('lint-all', ['scripts/lint.py', '--all']), ('lesson-check', ['scripts/lesson.py', 'check']),
              ('front-office', ['scripts/front_office.py', 'check']),
              ('catalogue', ['scripts/build_db.py', '--check']),
              ('check_tools', ['scripts/check_tools.py']), ('check_safety', ['scripts/check_safety.py']),
              ('tool-stages', ['scripts/tool_stages.py', 'check']), ('tool-record', ['scripts/tool_record.py', 'check']),
              ('board', ['scripts/board.py']), ('course_status', ['scripts/course_status.py']),
              ('desk_stats', ['scripts/desk_stats.py', str(raw / 'desk_stats.json')])]
        if arg == 'site':
            g += [('build_site', ['scripts/build_site.py', '--library', '--closet', '--courses']),
                  ('check_site', ['scripts/check_site.py'])]
    seen, out = set(), []
    for n, a in g:
        if n not in seen:
            seen.add(n)
            out.append((n, a))
    return out


def _count(course, folder, pattern):
    return len(list((ROOT / folder / course).glob(pattern)))


def _items(c):
    p = ROOT / 'data' / 'plans' / c / 'items.csv'
    if not p.exists():
        return 0
    with open(p, encoding='utf-8-sig', newline='') as f:
        return sum(1 for _ in csv.DictReader(f))


# (gate name or its prefix, what it counts, the count in its output, the least it must be; a course's gate asks the disk)
READS = [
    ('plan-links', 'plans', r'plan links: (\d+) plan\(s\) read', lambda c: 1),
    ('plan-', 'items', r'^\S+: (\d+) items and \d+ wrong answers checked', _items),
    ('lesson-check', None, None, None),
    ('lesson-', 'day files', r'lesson_course: \d+ failure\(s\) in (\d+) day\(s\)',
     lambda c: _count(c, 'courses', 'u*/d[0-9][0-9][0-9].md')),
    ('unitplan-', 'unit plans', re.compile(r'^(?:PASS|FAIL) \S+/s\d\d\.md', re.M),
     lambda c: _count(c, 'docs/courses', 's[0-9][0-9].md')),
    ('lint-', 'courses', r'^lint: \d+ line\(s\) over (\d+) course', lambda c: len(courses()) if c == 'all' else c != 'changed'),
    ('skills-', 'items', r'^skills: (\d+) item\(s\) read', _items),
    ('printday-', 'items', r'^printday \S+: (\d+) item\(s\) read', lambda c: 1),
    ('keyprep-', 'pages', r'^keyprep \S+: (\d+) page\(s\) read', lambda c: 1),
    ('ledger-files', 'ledgers', r'^ledger files: (\d+) on disk', lambda c: 1),
    ('ledger-', 'rows', r'ledger: (\d+) rows', lambda c: _ledgers(c)),
    ('rows-check', 'files', r'^rows check: (\d+) files', lambda c: 1),
    ('vocabulary-check', 'rows', r'^vocabulary: (\d+) row', lambda c: 1),
    ('keypages-check', 'pages', r'^keypages: (\d+) page', lambda c: 1),
    ('instruments', 'rows', r'^instruments: (\d+) rows', lambda c: 1),
    ('skel-guard', 'plans', r'^skel guard: (\d+) plan\(s\) read', lambda c: 1),
    ('check_safety', 'tools', r'^scanned (\d+) of \d+ tools', lambda c: _count('', 'tools', '*/tool.json')),
]
QUIET = set()        # a gate named here may pass without printing a line


def _ledgers(subject):
    """1 when any course of the subject has a ledger file, else 0: a subject whose first section is not written yet
    (Arts and Music, 2026-12-24) has nothing to read, and that is not a failure."""
    import ledger
    return int(any((ROOT / 'data' / 'plans' / c / 'ledger.csv').exists() for c in ledger.LADDER.get(subject, ())))


def unread(name, text, least=None):
    """The FAIL lines for a gate that looked at nothing: no output, a crash, or a count short of the disk. `least`
    replaces the count on disk (the self-test)."""
    if 'Traceback (most recent call last)' in text:
        why = next((l for l in reversed(text.splitlines()) if l.strip()), '')
        return ['FAIL gate-crashed: %s stopped before it finished (%s)' % (name, why.strip()[:160])]
    if not text.strip():
        return [] if name in QUIET else ['FAIL looked-at-nothing: %s printed nothing, so nothing shows it ran' % name]
    if name.startswith('selftest-'):
        return []
    for key, what, pat, disk in READS:
        if name != key and not (key.endswith('-') and name.startswith(key)):
            continue
        if what is None:
            return []
        c = name[len(key):]
        if key == 'plan-' and re.search(r'^sequence %s: ' % re.escape(c), text, re.M) and not re.search(pat, text, re.M):
            return []                      # a course at its scope: sequence.py checked days.csv, there are no items yet
        want = int(least if least is not None else disk(c))
        if isinstance(pat, str):
            m = re.search(pat, text, re.M)
            if not m:
                return ['FAIL looked-at-nothing: %s does not say how many %s it read' % (name, what)]
            got = int(m[1])
        else:
            got = len(pat.findall(text))
        if got < want and 'not a course in data/plans/frames.csv' in text:
            # the grade 4 pilot has plans but no frame row, so its check reads none of them: said, not failed, until
            # the pilot is given a row or taken out (main does not pass this yet)
            return ['note looked-at-nothing: %s read %d %s, %d on disk (no row in frames.csv)' % (name, got, what, want)]
        if got < want:
            return ['FAIL looked-at-nothing: %s read %d %s, %d on disk' % (name, got, what, want)]
        return []
    return []


def self_test():
    ok = True
    crash = 'x\n--- stderr ---\nTraceback (most recent call last):\n  File "a.py"\nModuleNotFoundError: No module named \'markdown\''
    for label, name, text, least, bad in [
            ('a gate that printed nothing', 'frame', '', None, True),
            ('a gate that crashed', 'lesson-x', crash, 0, True),
            ('a day check that read no day', 'lesson-x', 'lesson_course: 0 failure(s) in 0 day(s), 0 in day files', 9, True),
            ('a day check of a course with no days', 'lesson-x', 'lesson_course: 0 failure(s) in 0 day(s), 0 in day files', 0, False),
            ('a plan check short of the items', 'plan-x', 'x: 3 items and 0 wrong answers checked, 0 failure(s)', 4, True),
            ('a plan check of every item', 'plan-x', 'x: 4 items and 0 wrong answers checked, 0 failure(s)', 4, False),
            ('a scope-stage course', 'plan-x', 'sequence x: 0 failure(s)', 0, False),
            ('no unit plans found, with plans on disk', 'unitplan-x', 'no unit plans found for: x', 2, True),
            ('unit plans all read', 'unitplan-x', 'PASS docs/courses/x/s01.md\nFAIL docs/courses/x/s02.md (1)', 2, False),
            ('a pilot with no frame row is a note', 'unitplan-x', 'not a course in data/plans/frames.csv: x', 2, None),
            ('a ledger with files that read no rows', 'ledger-math', 'ledger: 0 rows', None, True),
            ('a ledger before its first section', 'ledger-arts', 'ledger: 0 rows', 0, False),
            ('a check that gives no count', 'rows-check', 'fine', None, True),
            ('a file check that read none', 'rows-check', 'rows check: 0 files, 0 problems', None, True),
            ('links are not a course named links', 'plan-links', 'plan links: 9 plan(s) read, 0 missing or out of date', None, False),
            ('a tool scan that came up short', 'check_safety', 'scanned 3 of 9 tools: all clean', 9, True)]:
        got = unread(name, text, least)
        good = (bool(got) and not any(FAILING.search(l) for l in got) if bad is None else
                bool(got) == bad and all(FAILING.search(l) for l in got))
        ok = ok and good
        print('%s %s' % ('ok    ' if good else 'FAILED', label))
    import contextlib
    import io
    import tempfile
    global modules_missing
    with tempfile.TemporaryDirectory() as t:
        good, other, empty, refused = (Path(t) / n for n in ('good', 'other', 'empty', 'refused'))
        for d in (good, other, empty):
            d.mkdir()
        for d in (good, other):
            (d / 'summary.csv').write_text('gate,exit,last_line\nx,0,fine\n', encoding='utf-8')
            (d / 'x.txt').write_text('fine\n', encoding='utf-8')
        real, modules_missing = modules_missing, lambda: ['PIL']
        try:
            run(('all', None), refused)
        except SystemExit:
            pass
        finally:
            modules_missing = real
        for label, da, db, want, words in [
                ('two runs with the same result pass', good, other, 0, None),
                ('a new run refused for a missing module fails and names it', good, refused, 1, 'has no PIL'),
                ('two runs that never started do not pass', refused, refused, 1, 'never started'),
                ('a new run with no result fails', good, empty, 1, 'never started'),
                ('a baseline that never started is said', refused, good, 0, 'baseline run never started')]:
            said = io.StringIO()
            with contextlib.redirect_stdout(said):
                got = compare_runs(da, db, 'self-test')
            hit = (got != 0) == bool(want) and (words is None or words in said.getvalue()) and 'GATE GONE' not in said.getvalue()
            ok = ok and hit
            print('%s %s' % ('ok    ' if hit else 'FAILED', label))
    with tempfile.TemporaryDirectory() as t:
        plans = Path(t) / 'data' / 'plans'
        plans.mkdir(parents=True)
        (plans / 'retired-courses.csv').write_text('id,title,date,replaced_by,kept_on\nold-a,A,2026-01-01,new-a,b\n'
                                                   'old-b,B,2026-01-01,new-a,b\n', encoding='utf-8')
        (plans / 'course-list.csv').write_text('id,subject\nnew-a,arts\nalgebra-i,math\n', encoding='utf-8')
        (plans / 'old-b').mkdir()
        got = retired_gates({'retired-check': '0'}, plans)
        for label, hit in [
                ('a retired course ends its own gates', got.get('plan-old-a') == 'old-a' and 'lesson-old-a' in got),
                ('a retired course with a folder left does not', 'plan-old-b' not in got),
                ('a course that is not retired does not', 'plan-algebra-i' not in got and 'ledger-math' not in got),
                ('a shared gate never does', 'rows-check' not in got),
                ('the ledger gate ends while no new course has a ledger', 'ledger-arts' in got),
                ('no gate ends when the retired check failed', not retired_gates({'retired-check': '1'}, plans)),
                ('no gate ends when the retired check never ran', not retired_gates({}, plans))]:
            ok = ok and hit
            print('%s %s' % ('ok    ' if hit else 'FAILED', label))
        (plans / 'new-a').mkdir()
        (plans / 'new-a' / 'ledger.csv').write_text('x\n', encoding='utf-8')
        hit = 'ledger-arts' not in retired_gates({'retired-check': '0'}, plans)
        ok = ok and hit
        print('%s %s' % ('ok    ' if hit else 'FAILED', 'the ledger gate must run once a new course has a ledger'))
    print('gate self-test: %s' % ('all passed' if ok else 'FAILED'))
    return 0 if ok else 1


NEEDS = ('markdown', 'pypdf', 'PIL')


def modules_missing():
    import importlib.util
    return [m for m in NEEDS if importlib.util.find_spec(m) is None]


def refuse(raw, why):
    """Stop before any gate runs, and leave the reason in the run's folder for `compare` (a refused run used to show
    only as one GATE GONE line a gate: PR 1885, 2026-12-22). The next run that starts clears it."""
    raw.mkdir(parents=True, exist_ok=True)
    (raw / 'DID-NOT-START').write_text(why + '\n', encoding='utf-8')
    raise SystemExit('gate: ' + why)


def not_started(d):
    """Why the run in this folder holds no result, or None when gates ran."""
    f = d / 'DID-NOT-START'
    if f.exists():
        return f.read_text(encoding='utf-8').strip()
    return None if exits(d) else 'no gate result is stored in %s' % d.name


def compare_runs(da, db, label, out_file=None):
    """compare_dirs for two saved runs, which says so when a run never started. A new run with no result always fails."""
    why = not_started(db)
    if why:
        print('gate: the new run never started, so nothing was compared: %s' % why)
        return 1
    why = not_started(da)
    if why:
        print('gate: the baseline run never started, so old failures show below as new: %s' % why)
    return compare_dirs(da, db, label, out_file)


def run(scope, raw, pats=(), summary=None):
    if modules_missing():             # backlog B4: the page checks crashed half way under a python without markdown
        refuse(raw, 'this python (%s) has no %s; run the gate with the project python, 3.13, and '
                    '`pip install -r requirements.txt`' % (sys.executable, ', '.join(modules_missing())))
    if raw.exists():
        shutil.rmtree(raw, ignore_errors=True)
    raw.mkdir(parents=True, exist_ok=True)
    jobs = [j for j in gates(scope, raw) if not pats or any(fnmatch.fnmatch(j[0], p) for p in pats)]
    if not jobs:
        refuse(raw, 'no gate matches %s' % ' '.join(pats))
    site = raw / 'dist'
    env = dict(os.environ, CURIO_DIST=str(site))

    def one(job):
        name, args = job
        p = subprocess.run(PY + args, cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace',
                           env=env)
        text = p.stdout + ('\n--- stderr ---\n' + p.stderr if p.stderr.strip() else '')
        none = unread(name, text)
        fails = [l for l in none if FAILING.search(l)]
        if none:
            text = text.rstrip('\n') + '\n' + '\n'.join(none) + '\n'
        (raw / (name + '.txt')).write_text(text, encoding='utf-8')
        last = next((l for l in reversed(text.splitlines()) if l.strip()), '')
        return name, p.returncode or (1 if fails else 0), last[:200]

    par = [j for j in jobs if j[0] not in SERIAL and j[0] not in SITE]
    with ThreadPoolExecutor(4) as ex:
        rows = list(ex.map(one, par))
    rows += [one(j) for j in jobs if j[0] in SERIAL]
    names = {j[0] for j in jobs}
    if 'build_site' in names:
        shutil.rmtree(site, ignore_errors=True)
        rows.append(one(('build_site', dict(jobs)['build_site'])))
    if 'check_site' in names:
        if not (site / 'index.html').exists():
            raise SystemExit('check_site needs build_site in the same run')
        rows.append(one(('check_site', ['scripts/check_site.py'])))
    rows.sort()
    for d in [raw] + ([summary] if summary else []):
        d.mkdir(parents=True, exist_ok=True)
        with open(d / 'summary.csv', 'w', encoding='utf-8', newline='') as f:
            w = csv.writer(f)
            w.writerow(['gate', 'exit', 'last_line'])
            w.writerows(rows)
    bad = [r for r in rows if r[1] != 0]
    print('%d gates run into %s; %d exited non-zero: %s' % (len(rows), raw.relative_to(ROOT).as_posix(), len(bad),
                                                           ', '.join(r[0] for r in bad) or 'none'))
    return rows


def rawdir(name):
    """A run folder: build/gates/<name>, or (older consolidation steps) docs/reviews/consolidation/<name>."""
    return RAW / name if (RAW / name).exists() else REVIEWS / name


def lines(p):
    if not p.exists():
        return set()
    return {l.strip() for l in p.read_text(encoding='utf-8').splitlines() if l.strip() and not NOISE.search(l)}


def exits(d):
    p = d / 'summary.csv'
    if not p.exists():
        p = REVIEWS / d.name / 'summary.csv'      # runs saved by the older runner keep it there
    if not p.exists():
        return {g.stem: '?' for g in d.glob('*.txt') if not g.stem.startswith('compare-')}
    return {r['gate']: r['exit'] for r in csv.DictReader(open(p, encoding='utf-8'))}


def retired_gates(eb, plans=None):
    """{gate: retired course id} for the gates that end when a course is retired on purpose. A gate counts only when its
    course is in data/plans/retired-courses.csv, no folder of that course is left, and the retired-check gate ran clean
    in the new run. A subject's ledger gate counts only when no course of the subject on the plan has a ledger file. Any
    other gate that vanishes is still a failure."""
    import retired
    plans = plans or ROOT / 'data' / 'plans'
    if eb.get('retired-check') != '0':
        return {}
    root = plans.parent.parent
    gone = [r['id'] for r in retired.read(plans / 'retired-courses.csv')[0]
            if r['id'] and not any((root / h / r['id']).exists() for h in retired.HOMES)]
    out = {'%s-%s' % (p, c): c for c in gone
           for p in ('plan', 'lesson', 'unitplan', 'lint', 'kit21', 'publish', 'printday', 'keyprep', 'skills')}
    listed = retired.read(plans / 'course-list.csv')[0]
    for s in {r['subject'] for r in listed if r.get('subject')}:
        new = {c for r in listed if r['subject'] == s for c in [r['id']]}
        old = {n.strip() for r in retired.read(plans / 'retired-courses.csv')[0] if r['id'] in gone
               for n in (r.get('replaced_by') or '').split(';')}
        if new & old and not any((plans / c / 'ledger.csv').exists() for c in new):
            out['ledger-' + s] = s
    return out


def compare_dirs(da, db, label, out_file=None, show=40):
    """Print what is new in run db against run da; return the number of failing findings."""
    out, fails, notes, orphans = [], 0, 0, 0
    ea, eb = exits(da), exits(db)
    off = retired_gates(eb) if set(ea) - set(eb) else {}
    ended = sorted(g for g in set(ea) - set(eb) if g in off)
    if ended:
        notes += len(ended)
        out.append('== %d gate(s) ended with their retired courses (data/plans/retired-courses.csv): %s'
                   % (len(ended), ', '.join(sorted({off[g] for g in ended}))))
    for g in sorted(set(ea) - set(eb) - set(ended)):
        out.append('== %s: GATE GONE (it ran in the baseline, not now)' % g)
        fails += 1
    for g in sorted(set(ea) & set(eb)):
        if ea[g] != eb[g] and '?' not in (ea[g], eb[g]):
            out.append('== %s: exit code %s -> %s' % (g, ea[g], eb[g]))
            fails += ea[g] == '0'
    for f in sorted(db.glob('*.txt')):
        before, now = lines(da / f.name), lines(f)
        # an orphan (a piece no day leans on yet) never blocks: section runs write pieces before their days, so
        # orphans are expected debt (orphan-merge rule, 2026-12-01). They are still listed, as "orphan" lines.
        ca = sum(1 for l in before if FAILING.search(l) and not ORPHAN.search(l))
        cb = sum(1 for l in now if FAILING.search(l) and not ORPHAN.search(l))
        extra = sorted(now - before)
        bad = [l for l in extra if FAILING.search(l) and not ORPHAN.search(l)]
        orph = [l for l in extra if ORPHAN.search(l)]
        orphans += len(orph)
        head = []
        if cb > ca:
            head.append('failing lines %d -> %d' % (ca, cb))
        elif cb < ca:
            head.append('failing lines fell %d -> %d' % (ca, cb))
        if not extra and not head:
            continue
        fails += len(bad) + (1 if cb > ca and not bad else 0)
        notes += len(extra) - len(bad) - len(orph)
        out.append('== %s (%d new line(s), %d failing)%s%s' % (
            f.stem, len(extra), len(bad), '' if (da / f.name).exists() else ' [no baseline file]',
            ('; ' + '; '.join(head)) if head else ''))
        out += ['  orphan ' + l if ORPHAN.search(l) else '  FAIL-NEW ' + l if FAILING.search(l) else '  note ' + l
                for l in extra]
    out.append('%s: %d failing finding(s), %d new note line(s), %d new orphan(s), not blocking'
               % (label, fails, notes, orphans))
    if out_file:
        out_file.parent.mkdir(parents=True, exist_ok=True)
        out_file.write_text('\n'.join(out) + '\n', encoding='utf-8')
    shown, per = [], {}
    for l in out:
        if l.startswith('=='):
            per = {'n': 0}
            shown.append(l)
        elif l.startswith('  '):
            per['n'] = per.get('n', 0) + 1
            if per['n'] <= show:
                shown.append(l)
            elif per['n'] == show + 1:
                shown.append('  ... (the rest is in %s)' % (out_file.relative_to(ROOT).as_posix() if out_file
                                                             else 'the stored compare'))
        else:
            shown.append(l)
    print('\n'.join(shown))
    return fails


def scope_of(a):
    if '--course' in a:
        return ('course', a[a.index('--course') + 1]), a[a.index('--course') + 1]
    if '--changed' in a:
        return ('changed', None), 'changed'
    if '--all' in a:
        return ('all', 'site' if '--site' in a else None), 'all'
    if '--gates' in a:
        f = Path(a[a.index('--gates') + 1])
        return ('names', [l.strip() for l in f.read_text(encoding='utf-8').splitlines() if l.strip()]), 'gates'
    raise SystemExit(__doc__)


def own_gates(course):
    """The gates that check only this course (plan, lesson, unitplan, lint). The subject's ledger gate and the shared
    gates run over many courses, so a course reads only their lines that name it (later.csv L135)."""
    return {n for n, _ in course_gates(course) if not n.startswith('ledger-')}


def names_course(line, course):
    """The line names the course as a whole id: 'algebra-i' is not named by 'algebra-ii' or 'algebra-i-x'."""
    return re.search(r'(?<![a-z0-9-])%s(?![a-z0-9-])' % re.escape(course), line) is not None


def course_view(src, dst, course):
    """A copy of a run with the course's own gates whole and every other gate cut to its lines that name the course,
    and only the own gates' exit codes, so course A's change never shows as a new line in course B's gate (L135)."""
    own = own_gates(course)
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True)
    for f in src.glob('*.txt'):
        text = f.read_text(encoding='utf-8')
        if f.stem not in own:
            text = '\n'.join(l for l in text.splitlines() if names_course(l, course))
        (dst / f.name).write_text(text, encoding='utf-8')
    rows = [r for r in csv.DictReader(open(src / 'summary.csv', encoding='utf-8'))] if (src / 'summary.csv').exists() \
        else []
    with open(dst / 'summary.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['gate', 'exit', 'last_line'])
        w.writerows([r['gate'], r['exit'], r['last_line']] for r in rows if r['gate'] in own)
    return dst


def current_failures(raw, course=None):
    """Every failing line in this run (for a course scope: its own gates' lines and the other gates' lines that name
    it, so a debt.csv count moves only when the course does, L135)."""
    out = []
    own = own_gates(course) if course else set()
    for f in sorted(raw.glob('*.txt')):
        for l in f.read_text(encoding='utf-8').splitlines():
            l = l.strip()
            if FAILING.search(l) and (not course or f.stem in own or names_course(l, course)):
                out.append('%s: %s' % (f.stem, l))
    return out


def main(a):
    if a[:1] == ['--self-test']:
        return self_test()
    if a[:1] == ['compare'] and len(a) == 3:
        return 1 if compare_runs(rawdir(a[1]), rawdir(a[2]), 'compare %s -> %s' % (a[1], a[2]),
                                 REVIEWS / a[2] / ('compare-%s.txt' % a[1])) else 0
    if a[:1] == ['plan'] and '--base' in a:
        names = pr_plan(diff_files(a[a.index('--base') + 1]))
        print('\n'.join(names) if names else 'all')
        return 0
    if a[:1] == ['list']:
        scope, _ = scope_of(a[1:] or ['--all'])
        print('\n'.join(n for n, _ in gates(scope, RAW / 'list')))
        return 0
    scope, key = scope_of(a)
    pats = []
    if '--only' in a:
        pats = a[a.index('--only') + 1].split(',')
    if '--save' in a:
        name = a[a.index('--save') + 1]
        raw, summary = RAW / name, REVIEWS / name
    else:
        raw, summary = RAW / ('now-' + key), None
    run(scope, raw, pats, summary)
    if scope[0] == 'all' and summary and not pats:   # a saved full run records the 16 end-goal tests (4.J)
        subprocess.run([sys.executable, '-X', 'utf8', str(ROOT / 'scripts' / 'goal_tests.py'), '--write'], cwd=ROOT)
    base = RAW / ('base-' + key)
    if scope[0] == 'course':
        return course_answer(scope[1], raw, base, pats, '--verbose' in a, '--baseline' in a, '--record' in a)
    if '--baseline' in a:
        store(raw, base)
        return 0
    if not base.exists():
        print('no stored baseline for %s: the failing lines are the whole answer (store one with --baseline)' % key)
        return 1 if current_failures(raw) else 0
    return 1 if compare_dirs(base, raw, 'gate %s against its baseline' % key, raw / 'compare.txt') else 0


def store(raw, base):
    # a gate that crashed (missing module, wrong python) must never become the baseline: every old line would then
    # count as new on each later run (the lane pile-ups of 2026-11-25, a python without markdown)
    crashed = sorted(f.name for f in raw.glob('*.txt') if 'Traceback (most recent call last)' in
                     f.read_text(encoding='utf-8', errors='replace'))
    if crashed:
        print('FAIL baseline not stored: these gates crashed (%s); run with the project python (%s)'
              % (', '.join(crashed), sys.executable))
        raise SystemExit(2)
    if base.exists():
        shutil.rmtree(base)
    shutil.copytree(raw, base)
    (base / 'BASE-COMMIT.txt').write_text(head() + '\n', encoding='utf-8')
    print('baseline stored: %s (commit %s)' % (base.relative_to(ROOT).as_posix(), head()[:9]))


def head():
    return subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def dirty(course):
    """Uncommitted or untracked files in the course's three homes (close review finding 1)."""
    out = subprocess.run(['git', 'status', '--porcelain', '--untracked-files=all', '--', 'data/plans/' + course,
                          'docs/courses/' + course, 'courses/' + course], cwd=ROOT, capture_output=True,
                         text=True).stdout
    return [l[3:] for l in out.splitlines() if l.strip()]


def rule_of(line):
    """A failing line's rule, for counts: 'copied-exit' from 'FAIL copied-exit: ...', else the words left once ids,
    numbers, paths and quotes are taken out (the first eight)."""
    t = re.sub(r'^[\w.-]+: ', '', line, count=1)          # the gate name current_failures puts in front
    t = re.sub(r'^\s*FAIL\s+', '', t)
    m = re.match(r'([a-z][a-z-]+): ', t)
    if m:
        return m[1]
    t = re.sub(r'"[^"]*"|\([^)]*\)|\[\[[^\]]*\]\]', ' ', t)
    words = [w for w in t.split() if not re.search(r'[\d/:]', w)]
    return ' '.join(words[:8]) or '(ids only)'


DEBT = ROOT / 'data' / 'plans' / 'debt.csv'


def record_debt(course, n, by):
    """One row per course per date in data/plans/debt.csv: the known failing lines a grade close leaves (close review,
    "what got worse" (c); 4.L row 8). The lead runs `gate.py --course <course> --record` at each grade close, after
    the cleanup job, on the committed course, so each grade's count can be read against the one before."""
    import datetime
    import rows
    rule = {}
    for (g, r), k in by.items():        # one rule can fail in two gates (a day check and a lesson check)
        rule[r] = rule.get(r, 0) + k
    top = '; '.join('%s %d' % (r, k) for r, k in sorted(rule.items(), key=lambda x: (-x[1], x[0]))[:5])
    rows.target = lambda c, t: DEBT
    rows.change('', 'debt', ['course', 'date'], {'course': course, 'date': datetime.date.today().isoformat(),
                                                'commit': head()[:9], 'failing': str(n), 'top_rules': top})


def course_answer(course, raw, base, pats, verbose, force_base, record=False):
    """A course run (close review findings 1 and 2). On a clean course (nothing uncommitted or untracked in its three
    homes) the run IS the baseline: it is stored with its commit, so each job starts from the committed state and no
    flag has to be remembered. On a changed course the run is compared with that baseline; with none it fails (exit
    2). --baseline on a changed course is refused, so a baseline can never absorb new work. Output: failing counts by
    gate and rule, then only the new lines; --verbose lists every failing line."""
    cur = current_failures(raw, course)
    if verbose:
        print('\n'.join('  ' + l for l in cur))
    by = {}
    for l in cur:
        k = (l.split(':', 1)[0], rule_of(l))
        by[k] = by.get(k, 0) + 1
    print('%d failing line(s) for %s now, by gate and rule%s:' % (len(cur), course,
                                                                  '' if verbose else ' (--verbose lists them)'))
    for (g, r), n in sorted(by.items(), key=lambda x: (-x[1], x[0])):
        print('  %6d  %s: %s' % (n, g, r))
    changed = dirty(course)
    if record:
        if changed or pats:
            print('FAIL --record: only a full run of a clean course is recorded (%s)' %
                  ('--only given' if pats else '%d uncommitted file(s)' % len(changed)))
            return 2
        record_debt(course, len(cur), by)
    if pats:
        print('(--only: a partial run is never stored as the baseline)')
    elif not changed:
        store(raw, base)
        print('%s has nothing uncommitted, so this run is its baseline. Change the course, then run the gate again.'
              % course)
        return 0
    elif force_base:
        print('FAIL --baseline refused: %s has %d uncommitted file(s) (%s); a baseline is taken only from the committed '
              'course' % (course, len(changed), ', '.join(changed[:3])))
        return 2
    if not base.exists():
        print('FAIL no baseline for %s, and it has %d uncommitted file(s) (%s): the gate cannot tell new lines from old. '
              'Run the gate before changing the course (the lead commits between jobs).'
              % (course, len(changed), ', '.join(changed[:3])))
        return 2
    bc = (base / 'BASE-COMMIT.txt').read_text(encoding='utf-8').strip() if (base / 'BASE-COMMIT.txt').exists() else ''
    if bc != head():
        print('note: the baseline is from commit %s, HEAD is %s; lines committed since then count as new'
              % (bc[:9] or 'unknown', head()[:9]))
    views = RAW / ('view-' + course)          # the shared gates cut to this course's lines, both sides (L135)
    return 1 if compare_dirs(course_view(base, views / 'base', course), course_view(raw, views / 'now', course),
                             'gate %s against its baseline' % course, raw / 'compare.txt') else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
