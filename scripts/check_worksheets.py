r"""Check the worksheet concept lists (docs/worksheets/<file>.md) against docs/WORKSHEETS-PLAN.md.

    python scripts/check_worksheets.py                 check every list, exit 1 on any problem
    python scripts/check_worksheets.py math ela        check some files
    python scripts/check_worksheets.py --units         list every unit: id, label, file
    python scripts/check_worksheets.py --modules <unit-id>   the modules a unit's sheets must cover

A unit is one class a teacher teaches: a grade of a K-12 subject (`ela-3`), a high school course (`algebra-1`) or a
language level (`spanish-novice-k5`). Each unit is a section in its file:

    ## ela-3: Grade 3 English Language Arts

    | # | Worksheet | Type | Module | Students |
    |---|---|---|---|---|
    | 1 | Who Is Telling? Point of View Sort | Practice | Point of View | Sort 12 sentences by narrator, then ... |

Module is a module title from data/modules.csv for that unit, or "-" when the unit has no modules yet.
"""
import csv, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / 'docs' / 'worksheets'
GRADES = ['k', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12']
LABEL = {g: 'Kindergarten' if g == 'k' else f'Grade {g}' for g in GRADES}
TYPES = {'Practice', 'Apply', 'Read and respond', 'Organizer', 'Diagram', 'Data and graphs', 'Lab', 'Map',
         'Timeline', 'Source analysis', 'Writing frame', 'Vocabulary', 'Review', 'Planner', 'Reflection', 'Log',
         'Critique', 'Puzzle'}
# Social studies classes left thin when the course list was redrawn to Massachusetts order (2026-11-13): their
# worksheets are written with each course's scope and sequence (data/plans/later.csv). Below the floor is a note.
REDRAWN = {'ss-2', 'ss-4', 'ss-5', 'world-hist-7', 'us-hist-8', 'world-hist-hs', 'world-hist-2', 'us-hist-1', 'us-hist-hs'}
COUNT = (30, 45)  # trimmed 2026-11-04: about 30 hand-written sheets a class, generator sheets on top
MIN_PER_MODULE = 1  # was 2; the trim left 97 ELA modules with one sheet (docs/ROADMAP.md, thin areas after the trim)
WORDS = 30  # max words in the Students cell

# file -> [(course_id, mode)]; mode: 'grades' (one unit per grade), 'course' (one unit), 'levels' (language levels),
# 'part' (a unit id from PARTS: one strand of another course)
FILES = {
    'math': [('math-k8', 'grades'), ('algebra-1', 'course'), ('geometry', 'course'), ('algebra-2', 'course'),
             ('precalculus', 'course'), ('statistics', 'course'), ('calculus', 'course')],
    'ela': [('ela-k12', 'grades')],
    'science': [('science-k5', 'grades'), ('science-ms', 'grades'), ('earth-space', 'course'), ('biology', 'course'),
                ('chemistry', 'course'), ('physics', 'course'), ('environmental', 'course')],
    'social-studies': [('ss-k5', 'grades'), ('world-geo-6', 'course'), ('world-hist-7', 'course'),
                       ('us-hist-8', 'course'), ('world-hist-hs', 'course'), ('world-hist-2', 'course'),
                       ('us-hist-1', 'course'), ('us-hist-hs', 'course'),
                       ('government', 'course'), ('economics', 'course'), ('personal-finance', 'part'),
                       ('psychology', 'course')],
    'visual-arts': [('visual-arts-k-2', 'grades'), ('visual-arts-3-5', 'grades'), ('visual-arts-6-8', 'grades'), ('visual-arts-9-12', 'grades')], 'media-arts': [('media-arts-k-2', 'grades'), ('media-arts-3-5', 'grades'), ('media-arts-6-8', 'grades'), ('media-arts-9-12', 'grades')],
    'music': [('music-k-2', 'grades'), ('music-3-5', 'grades'), ('music-6-8', 'grades'), ('music-9-12', 'grades')], 'theater': [('theater-k-2', 'grades'), ('theater-3-5', 'grades'), ('theater-6-8', 'grades'), ('theater-9-12', 'grades')], 'dance': [('dance-k-2', 'grades'), ('dance-3-5', 'grades'), ('dance-6-8', 'grades'), ('dance-9-12', 'grades')],
    'health': [('health-k-2', 'grades'), ('health-3-5', 'grades'), ('health-6-8', 'grades'), ('health-9-12', 'grades')],
    'pe': [('pe-k-2', 'grades'), ('pe-3-5', 'grades'), ('pe-6-8', 'grades'), ('pe-9-12', 'grades')],
    'computer-science': [('cs-k12', 'grades')], 'library': [('library-k', 'grades'), ('library-1', 'grades'), ('library-2', 'grades'), ('library-3', 'grades'),
                 ('library-4', 'grades'), ('library-5', 'grades'), ('library-6-8', 'grades'), ('library-9-12', 'grades')],
    'sel': [('sel-k-2', 'grades'), ('sel-3-5', 'grades'), ('sel-6-8', 'grades'), ('sel-9-12', 'grades')],
    'eld': [('eld-k-2', 'grades'), ('eld-3-5', 'grades'), ('eld-6-8', 'grades'), ('eld-9-12', 'grades')],
    'world-languages': [('spanish', 'levels'), ('french', 'levels'), ('asl', 'levels')],
    'cte': [('cte-explore', 'grades'), ('cte-pathways', 'course')],
}
# A part is a unit of its own inside a course: its own list, page and ids, drawing one strand of that course's modules,
# which the course's own unit then leaves out. Personal Finance is taught in Economics units 8 and 9 (Cory,
# 2026-11-26); its worksheet unit keeps the id personal-finance, so its Supply Closet links stay (2026-12-02).
PARTS = {'personal-finance': ('economics', 'Personal Finance')}
LEVELS = [('novice-k5', 'Novice, grades K-5', 'Novice', 'k-5'), ('novice', 'Novice, grades 6-12', 'Novice', '6-12'),
          ('intermediate', 'Intermediate', 'Intermediate', '6-12'), ('advanced', 'Advanced', 'Advanced', '9-12')]


def span(g):
    """'3-5' -> {'3','4','5'}; 'k' -> {'k'}"""
    if '-' not in g:
        return {g}
    a, b = g.split('-')
    return set(GRADES[GRADES.index(a):GRADES.index(b) + 1])


def units():
    """unit id -> dict(label, file, modules=[titles])"""
    courses = {r['course_id']: r for r in csv.DictReader(open(ROOT / 'data' / 'courses.csv', encoding='utf-8'))}
    mods = list(csv.DictReader(open(ROOT / 'data' / 'modules.csv', encoding='utf-8')))
    out = {}
    claimed = set(PARTS.values())
    for f, parts in FILES.items():
        for cid, mode in parts:
            if mode == 'part':
                base, strand = PARTS[cid]
                c = courses[base]
                out[cid] = dict(label=strand, file=f, course=base, grade=c['typical_grade'] or c['grades'],
                                modules=[m['title'] for m in mods if m['course_id'] == base and m['strand'] == strand])
                continue
            c = courses[cid]
            mine = [m for m in mods if m['course_id'] == cid and (cid, m['strand']) not in claimed]
            if f == 'library':  # per-grade K to 5 courses share their band's modules (2026-11-21, Desk q-fix-library-1)
                mine = [m for m in mods if m['subject'] == 'library' and span(m['grade']) & span(c['grades'])]
            if mode == 'course':
                out[cid] = dict(label=c['title'], file=f, course=cid, grade=c['typical_grade'] or c['grades'],
                                modules=[m['title'] for m in mine])
            elif mode == 'grades':
                stem = cid.split('-k')[0] if cid.endswith(('-k12', '-k5', '-k8')) else cid
                if re.search(r'-(k-2|3-5|6-8|9-12)$', cid):  # band courses keep the old per-grade unit ids (2026-11-21)
                    stem = re.sub(r'-(k-2|3-5|6-8|9-12)$', '', cid)
                elif f == 'library':  # per-grade library-k to library-5 keep the unit ids library-k to library-5
                    stem = re.sub(r'-(k|[1-5])$', '', cid)
                for g in sorted(span(c['grades']), key=GRADES.index):
                    title = c['title'].split(', grade' if f == 'library' else ', grades')[0].split(', kindergarten')[0] if cid not in ('math-k8', 'science-k5', 'ss-k5') else \
                        {'math-k8': 'Math', 'science-k5': 'Science', 'ss-k5': 'Social Studies'}[cid]
                    out[f'{stem}-{g}'] = dict(label=f'{LABEL[g]} {title}', file=f, course=cid, grade=g,
                                              modules=[m['title'] for m in mine if g in span(m['grade'])])
            else:
                name = c['title'].split(' (')[0]
                for key, label, strand, grades in LEVELS:
                    if cid == 'french' and key == 'novice-k5':
                        continue
                    out[f'{cid}-{key}'] = dict(label=f'{name}, {label}', file=f, course=cid, grade=grades, level=label,
                                               modules=[m['title'] for m in mine if m['strand'] == strand])
    return out


SECTION = re.compile(r'^## ([a-z0-9-]+): (.+)$', re.M)
ROW = re.compile(r'^\|\s*(\d+)\s*\|(.+)\|\s*$')


def rows(f):
    """All concept rows of one file -> {unit id: [dict(n, title, type, module, does)]}"""
    out, unit = {}, None
    for line in (DIR / f'{f}.md').read_text(encoding='utf-8').splitlines():
        if m := SECTION.match(line):
            unit = m.group(1)
            out[unit] = []
        elif unit and (r := ROW.match(line)):
            cells = [c.strip() for c in r.group(2).split('|')]
            if len(cells) == 4:
                out[unit].append(dict(n=int(r.group(1)), title=cells[0], type=cells[1], module=cells[2], does=cells[3]))
    return out


def check_file(f, U):
    path = DIR / f'{f}.md'
    if not path.exists():
        return [f'{f}: missing {path.relative_to(ROOT)}'], []
    text = path.read_text(encoding='utf-8')
    problems, titles = [], []
    say = problems.append
    heads = list(SECTION.finditer(text))
    want = [u for u, d in U.items() if d['file'] == f]
    got = [m.group(1) for m in heads]
    if got != want:
        say(f'{f}: units {got}, want {want} in that order')
    for i, m in enumerate(heads):
        uid = m.group(1)
        if uid not in U:
            say(f'{f}: unknown unit {uid}')
            continue
        if m.group(2).strip() != U[uid]['label']:
            say(f'{uid}: heading label should be {U[uid]["label"]!r}')
        body = text[m.end():heads[i + 1].start() if i + 1 < len(heads) else len(text)]
        rows = [ROW.match(l) for l in body.splitlines()]
        rows = [r for r in rows if r]
        nums = [int(r.group(1)) for r in rows]
        if nums != sorted(set(nums)) or (nums and nums[0] < 1):
            say(f'{uid}: rows not numbered in rising order (gaps are fine: numbers are ids since the 2026-11-04 trim)')
        if not COUNT[0] <= len(rows) <= COUNT[1]:
            if uid in REDRAWN and len(rows) < COUNT[0]:
                print(f'note: {uid}: {len(rows)} worksheets after the 2026-11-13 redraw; filled with its scope and sequence')
            else:
                say(f'{uid}: {len(rows)} worksheets, want {COUNT[0]}-{COUNT[1]}')
        mods = U[uid]['modules']
        used, seen = Counter(), set()
        for r in rows:
            cells = [c.strip() for c in r.group(2).split('|')]
            n = r.group(1)
            if len(cells) != 4:
                say(f'{uid} #{n}: {len(cells)} cells')
                continue
            title, kind, mod, does = cells
            key = re.sub(r'[^a-z0-9]+', ' ', title.lower()).strip()
            if not title or key in seen:
                say(f'{uid} #{n}: empty or repeated title {title!r}')
            seen.add(key)
            titles.append((uid, title))
            if kind not in TYPES:
                say(f'{uid} #{n}: type {kind!r}')
            if mods and mod not in mods:
                say(f'{uid} #{n}: module {mod!r} is not one of this unit\'s modules')
            if not mods and mod != '-':
                say(f'{uid} #{n}: unit has no modules, use "-"')
            used[mod] += 1
            w = len(does.split())
            if not 6 <= w <= WORDS:
                say(f'{uid} #{n}: Students cell has {w} words')
        for mt in mods:
            if used[mt] < MIN_PER_MODULE:
                say(f'{uid}: module {mt!r} has {used[mt]} sheets, want at least {MIN_PER_MODULE}')
        types = Counter(c for r in rows for c in [r.group(2).split('|')[1].strip()])
        if rows and types.most_common(1)[0][1] > 0.6 * len(rows):
            say(f'{uid}: one type is over 60% of the list')
        if len(types) < 4 and rows:
            say(f'{uid}: fewer than 4 types')
    if '—' in text:
        say(f'{f}: em dash')
    if re.search(r'\bCurio\b(?! Class)', text):
        say(f'{f}: "Curio" alone')
    return problems, titles


def main(args):
    U = units()
    if args[:1] == ['--units']:
        for u, d in U.items():
            print(f'{u}\t{d["label"]}\t{d["file"]}\t{len(d["modules"])} topics')
        return 0
    if args[:1] == ['--modules']:
        for u in args[1:]:
            print(f'{u}: {U[u]["label"]}')
            for m in U[u]['modules']:
                print(f'  {m}')
        return 0
    files = args or list(FILES)
    problems, total = [], 0
    for f in files:
        p, t = check_file(f, U)
        problems += p
        total += len(t)
    for p in problems:
        print(p)
    print(f'{total} worksheets checked, {len(problems)} problems')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
