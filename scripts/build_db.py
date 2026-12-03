"""Build data/modules.csv and data/curioclass.db from data/modules/*.txt and the catalog CSVs.

Run from the repo root:  python scripts/build_db.py
Fails loudly on bad rows so the data stays clean, and writes nothing when it fails.
`python scripts/build_db.py --check` writes nothing and exits 1 when data/modules.csv or data/grade_subjects.csv
differ from a fresh build (data/modules/*.txt is the source; never edit data/modules.csv by hand).
"""
import csv, io, re, sqlite3, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from standards import validate

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data'
GRADES = ['k'] + [str(i) for i in range(1, 13)]


def expand(span):
    a, _, b = span.partition('-')
    b = b or a
    if a not in GRADES or b not in GRADES:
        raise ValueError(f'bad grade span {span!r}')
    return GRADES[GRADES.index(a):GRADES.index(b) + 1]


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def kept_ids():
    """computed module id -> the id it keeps (data/modules/kept-ids.csv: a moved module keeps its first id)."""
    p = DATA / 'modules' / 'kept-ids.csv'
    if not p.exists():
        return {}
    return dict(l.strip().split(',') for l in p.read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#'))


KEPT = kept_ids()


def read_csv(name):
    with open(DATA / name, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


courses = {c['course_id']: c for c in read_csv('courses.csv')}

CHECK = '--check' in sys.argv[1:]


def csv_text(header, rows):
    """CSV text with LF line ends, so a rebuild on any machine is byte-stable."""
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue()


# grade_subjects.csv is derived from courses.csv (written below, only once every module row passes)
grade_subjects = csv_text(['grade', 'subject', 'course_id', 'core'],
                          [[g, c['subject'], c['course_id'], c['core']] for c in courses.values() for g in expand(c['grades'])])
errors, modules, seen = [], [], set()

for path in sorted((DATA / 'modules').glob('*.txt')):
    for n, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip() or line.startswith('#'):
            continue
        parts = line.split('|')
        where = f'{path.name}:{n}'
        if len(parts) != 6:
            errors.append(f'{where}: expected 6 fields, got {len(parts)}')
            continue
        grade, course, strand, title, desc, standards = (p.strip() for p in parts)
        if course not in courses:
            errors.append(f'{where}: unknown course {course}')
            continue
        try:
            grades = expand(grade)
            cgrades = set(expand(courses[course]['grades']))
            # library has one course per grade K to 5: a band topic sits on its band's first-grade course
            fits = grades[0] in cgrades if courses[course]['subject'] == 'library' else set(grades) <= cgrades
            if not fits:
                errors.append(f'{where}: grade {grade} outside course {course} ({courses[course]["grades"]})')
        except ValueError as e:
            errors.append(f'{where}: {e}')
            continue
        codes = [c.strip() for c in standards.split(';') if c.strip()]
        frameworks = [validate(c) for c in codes]
        if not codes or None in frameworks:
            errors.append(f'{where}: invalid or missing standards code(s) in {standards!r}')
            continue
        standards = ';'.join(codes)
        subject = courses[course]['subject']
        mid = f'{subject}-{grade}-{slug(title)}'
        mid = KEPT.get(mid, mid)
        if mid in seen:
            errors.append(f'{where}: duplicate module id {mid}')
        seen.add(mid)
        modules.append(dict(module_id=mid, subject=subject, grade=grade, course_id=course,
                            strand=strand, title=title, description=desc, standards=standards,
                            frameworks=';'.join(dict.fromkeys(frameworks)), source=path.name))

if errors:
    print('\n'.join('FAIL build_db ' + e for e in errors))
    sys.exit(1)

fields = ['module_id', 'subject', 'grade', 'course_id', 'strand', 'title', 'description', 'standards', 'frameworks', 'source']
built = {'modules.csv': csv_text(fields, [[m[k] for k in fields] for m in modules]), 'grade_subjects.csv': grade_subjects}
if CHECK:
    stale = [n for n, text in built.items() if (DATA / n).read_text(encoding='utf-8') != text]
    if stale:
        print('FAIL build_db --check: ' + ', '.join(f'data/{n}' for n in stale) + ' differ from data/modules/*.txt and '
              'data/courses.csv; run python scripts/build_db.py and commit the result')
        sys.exit(1)
    print(f'build_db --check: {len(modules)} topics, data/modules.csv and data/grade_subjects.csv match their sources')
    sys.exit(0)
for n, text in built.items():
    (DATA / n).write_text(text, encoding='utf-8', newline='')

db_path = DATA / 'curioclass.db'
db_path.unlink(missing_ok=True)
db = sqlite3.connect(db_path)
for name in ['grades', 'bands', 'subjects', 'courses', 'grade_subjects', 'tool-types', 'tools', 'modules']:
    rows = read_csv(f'{name}.csv')
    table = name.replace('-', '_')
    cols = list(rows[0].keys())
    db.execute(f'CREATE TABLE {table} ({", ".join(f"\"{c}\" TEXT" for c in cols)})')
    db.executemany(f'INSERT INTO {table} VALUES ({",".join("?" * len(cols))})',
                   [[r[c] for c in cols] for r in rows])
db.execute('CREATE TABLE module_grades (module_id TEXT, grade TEXT)')
db.executemany('INSERT INTO module_grades VALUES (?,?)',
               [(m['module_id'], g) for m in modules for g in expand(m['grade'])])
db.commit()

# Coverage: modules per subject per grade (a band-level module counts in each grade it spans)
subjects = [s['subject_id'] for s in read_csv('subjects.csv')]
counts = dict(db.execute('SELECT m.subject || "|" || g.grade, count(*) FROM modules m '
                         'JOIN module_grades g USING(module_id) GROUP BY 1').fetchall())
print(f'{len(modules)} topics\n')
print('subject'.ljust(18) + ''.join(g.rjust(4) for g in GRADES))
for s in subjects:
    print(s.ljust(18) + ''.join(str(counts.get(f'{s}|{g}', '.')).rjust(4) for g in GRADES))
db.close()
