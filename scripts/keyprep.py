"""Key-read prep checks: the setup faults blind key readers kept finding by hand (Lemay asked for them as scripts and
gate checks, 2026-12-08; docs/reviews/key-read-efficiency.md, grades 2 to 4).

Each check asks whether a blind reader (scripts/keyread.py) will see a child's page the way a child does. They run
on a course's pages before any key read, and the gate runs them for the courses in COURSES below.

    python -X utf8 scripts/keyprep.py check <course> [unit]    FAIL lines; exit 1 if any
    python -X utf8 scripts/keyprep.py --self-test

The checks:
  held       a page a child uses prints a check item's answer, so keyread holds it back from readers. Declare it
             (<!-- keyread: choices <ids> -->) when the answer is a line the child reads or picks, or move the answer.
  teacher    a page that opens "Teacher only" has no `audience: teacher` line, so readers are shown it (and its notes).
  title      a page's title uses a word keyread treats as teacher-only (teacher, key, answer, score...), so readers see
             nothing of the page.
  refused    a page the day prints per child, or links on its student page, is refused to readers as a key, teacher,
             family or record page (its file name or front matter says so).
  exit       an [[id]] under an exit-ticket heading is not a check item, so no key read covers it ("Exit box" goes in
             its practice column).
"""
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import keyread  # noqa: E402

ROOT = keyread.ROOT
COURSES = ('social-studies-grade-5',)   # checked by the gate; a course joins once its prep faults are cleared (before its first key read)
FRONT = re.compile(r'\A---\n(.*?)\n---\n', re.S)
PRINT = re.compile(r'^print:\s*(.*)$', re.M)
NAMED = re.compile(r'([\w.-]+\.(?:md|svg|png))')
EXITHEAD = re.compile(r'^#{2,6}\s.*\bexit\b', re.I)
HEAD = re.compile(r'^#{1,6}\s')
CODE = re.compile(r'\[\[([\w.-]+)\]\]')


def units(course):
    return sorted({(r.get('unit') or '').split('.')[0] for r in keyread.read_csv(keyread.plans(course) / 'days.csv')
                   if (r.get('unit') or '').split('.')[0].isdigit()}, key=int)


def body_lines(raw):
    m = FRONT.match(raw)
    return (raw[m.end():] if m else raw).split('\n')


def opens_teacher_only(raw):
    """The first paragraph after the page title opens "Teacher only"."""
    for ln in body_lines(raw):
        if not ln.strip() or HEAD.match(ln):
            continue
        return bool(keyread.TEACHER.match(ln))
    return False


def title(raw):
    for ln in body_lines(raw):
        m = re.match(r'#\s+(.*)', ln)
        if m:
            return m.group(1).strip()
        if ln.strip():
            return ''
    return ''


def per_child(raw, folder):
    """Pieces of the day's folder named in the materials line's per-child part (not ones the student page only
    incorporates, which the day page itself prints)."""
    m = FRONT.match(raw)
    mat = re.search(r'^materials:\s*(.*)$', m.group(1), re.M) if m else None
    if not mat or 'per child' not in mat.group(1).lower():
        return set()
    part = re.split(r'(?i)per child:?', mat.group(1), maxsplit=1)[1]
    part = re.split(r'(?i)per class|per group|teacher only|teacher-only|teacher:|adult', part)[0]
    part = re.sub(r'(?i)incorporating\s+[\w.-]+', ' ', part)
    stems = {f.stem: f.name for f in folder.glob('*.md')}
    return {stems[w] for w in re.findall(r'[\w-]+', part) if w in stems}


def student_side(raw):
    out, on = [], False
    for ln in raw.split('\n'):
        h = re.match(r'(#{1,6})\s+(.*)', ln)
        if h and len(h.group(1)) == 2:
            on = h.group(2).strip().lower().startswith('student page')
        if on:
            out.append(ln)
    return '\n'.join(out)


def check(course, only=None):
    fails = []
    check.read = 0
    base = keyread.ROOT / 'courses' / course
    every = keyread.read_csv(keyread.plans(course) / 'items.csv')
    checks = {r['item_id'] for r in every if keyread.is_check(r)}
    known = {r['item_id'] for r in every}
    for u in units(course):
        if only and u != str(only):
            continue
        items = keyread.unit_items(course, u)
        if items:
            _, withheld = keyread.student_pages(course, u, items)
            for p, ids in sorted(withheld.items()):
                fails.append('FAIL held %s: prints the answer of %s; declare choices or move the answer'
                             % (p, ', '.join(ids)))
        for f in sorted(base.glob(keyread.unit_dir(u) + '/*.md')):
            check.read += 1
            raw = f.read_text(encoding='utf-8', errors='replace')
            shown = keyread.refusal(f) is None
            day = bool(re.fullmatch(r'd\d+\.md', f.name))
            if shown and not day and opens_teacher_only(raw):
                fails.append('FAIL teacher %s: opens "Teacher only" but has no audience: teacher line' % keyread.rel(f))
            if shown and not day and keyread.KEYHEAD.search(title(raw)) and not keyread.TEACHER.search(title(raw)):
                fails.append('FAIL title %s: title "%s" hides the whole page from readers' % (keyread.rel(f), title(raw)))
            if not day:
                continue
            named = per_child(raw, f.parent) | set(NAMED.findall(student_side(raw)))
            for n in sorted(named):
                p = f.parent / n
                if p.suffix == '.md' and p.exists():
                    why = keyread.refusal(p)
                    if why and not re.search(r'^piece:\s*(family|record|opener)\s*$', p.read_text(encoding='utf-8', errors='replace')[:800], re.M):
                        fails.append('FAIL refused %s: %s prints it for children, but readers are refused it (%s)'
                                     % (keyread.rel(p), f.name, why))
            under = False
            for ln in raw.split('\n'):
                if HEAD.match(ln):
                    under = bool(EXITHEAD.match(ln))
                    continue
                if under:
                    for i in CODE.findall(ln):
                        if i in known and i not in checks:
                            fails.append('FAIL exit %s: %s is under an exit heading but is not a check item'
                                         % (keyread.rel(f), i))
    return fails


def self_test():
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        keyread.ROOT = root
        try:
            c = 'demo'
            (root / 'data' / 'plans' / c).mkdir(parents=True)
            (root / 'data' / 'plans' / c / 'days.csv').write_text('day,unit\n1,1.1\n', encoding='utf-8')
            (root / 'data' / 'plans' / c / 'items.csv').write_text(
                'item_id,stretch,unit,day,check,practice,judged,stem,answer,path,steps\n'
                's01-X1,1,1.1,1,exit,,teacher,Where is the river?,East.,,\n'
                's01-P1,1,1.1,1,practice,,teacher,Draw a river.,A river.,,\n', encoding='utf-8')
            d = root / 'courses' / c / 'u01-1'
            d.mkdir(parents=True)
            (d / 'd001.md').write_text('---\npiece: day\nmaterials: Per child: pencil, exit-1-key. Per class: x\n---\n'
                                       '## Teacher page\n#### 5 min. Exit ticket\n[[s01-X1]] [[s01-P1]]\n'
                                       '## Student page\n[[s01-X1]]\n', encoding='utf-8')
            (d / 'exit-1-key.md').write_text('---\npiece: blank\n---\n# Card\nRiver card.\n', encoding='utf-8')
            (d / 'notes.md').write_text('---\npiece: blank\n---\n# Notes\n\nTeacher only. Keep it.\n', encoding='utf-8')
            (d / 'inset.md').write_text('---\npiece: blank\n---\n# Inset, teacher-held\n\nA map.\n', encoding='utf-8')
            got = ' '.join(check(c))
            for want in ('FAIL refused', 'FAIL teacher', 'FAIL title', 'FAIL exit', 's01-P1'):
                assert want in got, (want, got)
            assert 's01-X1 is under' not in got, got
        finally:
            keyread.ROOT = ROOT
    print('keyprep self-test: ok')


def main(argv):
    if argv[:1] == ['--self-test']:
        return self_test()
    if len(argv) < 2 or argv[0] != 'check':
        print(__doc__)
        return 2
    fails = check(argv[1], argv[2] if len(argv) > 2 else None)
    for f in fails:
        print(f)
    print('keyprep %s: %d page(s) read, %d fault(s)' % (argv[1], check.read, len(fails)))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]) or 0)
