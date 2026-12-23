"""Sections and days for the course pages (docs/SITE-DESIGN.md; DESK-ANSWERS 2026-11-15, L23).

A day is one source file, courses/<course>/u<unit>-<section>/d<day>.md. It is published inside its section's page,
/courses/<course>/unit-<n>/section-<m>/, as an anchor (#day-<day>), never as a page of its own: one page per section
keeps the site under the host's file cap as courses grow. Each day carries the six views of the design, built from
the pages `scripts/lesson.py build` already writes to build/lessons/ (so run that first):

    Teach      dNNN-teacher.html         #day-N
    Project    dNNN-display.html         #day-N-project
    Student    dNNN-student.html         #day-N-student (and dNNN-student-large.html, #day-N-large)
    Key        dNNN-key.html             #day-N-key
    Print      a list of the day's printables, each a file under the section's print/ folder
    At home    dNNN-home.html            #day-N-home

The views switch with :target, so the tabs are plain links and work with no script; a small script only marks the
open tab and prints one view at a time. The print pages' own styles (lesson.CSS) are scoped to .lv so a view looks
like its printed sheet.

    python -X utf8 scripts/day_pages.py <course>     list the sections and days found, and which views each has
"""
import csv
import html
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COURSES = ROOT / 'courses'
LESSONS = ROOT / 'build' / 'lessons'
FOLDER = re.compile(r'^u(\d+)-(\d+)$')
DAY = re.compile(r'^d(\d+)\.md$')
VIEWS = [('teach', 'Teach', 'teacher'), ('project', 'Project', 'display'), ('student', 'Student', 'student'),
         ('key', 'Key', 'key'), ('print', 'Print', None), ('home', 'At home', 'home')]
KIND = {'Check': 'Assessment'}
# rows of the teacher page's header table that are for the writers, or said above the tabs already: the file paths
# a day leans on, the version line, the At home page's file name and the day line
# the version line's internal status in a page's foot ("signed off <date>, not ready, not yet taught"): kept on the
# teacher-only views, dropped from what students see (2026-12-01: public pages say only "Draft")
STATUS = re.compile(r',\s*(?:grade read \d{4}-\d\d-\d\d|signed off \d{4}-\d\d-\d\d|not ready|not yet taught)')
# a section of a child-facing sheet that is for the teacher (its key, look-fors, notes): cut from the copy children
# get; the whole sheet is published beside it as <name>-teacher.html, marked teacher only (2026-12-01)
TEACHER_HEAD = re.compile(r'^(?:key\b.*|.*\bkey \(teacher.*|teacher key|teacher only.*|teacher|for the teacher|'
                          r'teacher note|teacher background|notes for the teacher|look-fors \(teacher\)|'
                          r'wrong-answer letters|what the teacher needs to know|s\d+-[a-z0-9-]+-(?:key|answer)|'
                          r'.*\(not shown to children\))$', re.I)
TEACHER_SECTION = re.compile(r'<(h[23])>(.*?)</\1>(.*?)(?=<h[23][ >]|<div class="foot"|</body>|\Z)', re.S)


def child_copy(text):
    """The sheet with its teacher sections cut, and whether anything was cut."""
    cut = [False]
    def one(m):
        if TEACHER_HEAD.match(html.unescape(re.sub(r'<.*?>', '', m.group(2))).strip()):
            cut[0] = True
            return ''
        return m.group(0)
    return TEACHER_SECTION.sub(one, text), cut[0]


DAY_FILE = re.compile(r'd\d{3}-(?:teacher|student|student-large|exit|key|display|home)\.html$')   # the day's own pages; d158-ticket is a sheet
INTERNAL_ROWS = re.compile(r'<tr><td>(?:Day|Leans on|Version|At home|Uses when it exists)</td><td>.*?</td></tr>', re.S)
# a source file named in a print line, "(pod-pictures.md)" or "(u06-1 record.md)": the sheet's title says it already
MD_REF = re.compile(r'(?:(?:courses|docs)/[A-Za-z0-9/_-]*/)?(u\d\d-\d+ )?\b([A-Za-z0-9][A-Za-z0-9-]*)\.md\b')   # any other mention of a source file
MD_NAME = re.compile(r'\s*\((?:u\d\d-\d+ )?[a-z0-9-]+\.md\)')


def held(course):
    """Section ids of a course kept off every public page (data/plans/holds.csv), as {'7.2'}. The row says why and
    what ends the hold; deleting it shows the section again."""
    p = ROOT / 'data' / 'plans' / 'holds.csv'
    if not p.exists():
        return set()
    with open(p, encoding='utf-8') as f:
        return {r['section'] for r in csv.DictReader(f) if r['course'] == course}


def body(path):
    """The inside of a lesson.py page's <body>, or '' when the page was not built."""
    if not path.exists():
        return ''
    m = re.search(r'<body[^>]*>(.*)</body>', path.read_text(encoding='utf-8'), re.S)
    return m.group(1) if m else ''


def title_of(path):
    m = re.search(r'<title>(.*?)</title>', path.read_text(encoding='utf-8'), re.S)
    return html.unescape(m.group(1)) if m else path.stem


def head(md):
    """The day file's header block and its title line."""
    text = md.read_text(encoding='utf-8')
    h = {}
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ':' in line:
                k, v = line.split(':', 1)
                h[k.strip()] = v.strip()
    t = re.search(r'^# (.+)$', text, re.M)
    return h, (t.group(1).strip() if t else md.stem)


def scoped_css():
    """lesson.CSS with every rule scoped to .lv (body.x becomes .lv.x); the @page rule is dropped."""
    sys.path.insert(0, str(ROOT / 'scripts'))
    import lesson  # noqa: E402
    css = re.sub(r'/\*.*?\*/', '', lesson.CSS, flags=re.S)
    css = re.sub(r'@page\s*\{[^}]*\}', '', css)
    out = []
    for sel, rule in re.findall(r'([^{}]+)\{([^{}]*)\}', css):
        parts = []
        for x in sel.split(','):
            x = x.strip()
            if not x:
                continue
            if x.startswith('body'):
                parts.append('.lv' + x[4:])
            else:
                parts.append('.lv ' + x)
        out.append('%s{%s}' % (','.join(parts), rule.strip()))
    return '\n'.join(out)


def days_csv(course):
    f = ROOT / 'data' / 'plans' / course / 'days.csv'
    if not f.exists():
        return {}
    return {r['day']: r for r in csv.DictReader(open(f, encoding='utf-8'))}


def version_label(v):
    """The day file's version line, kept to what a teacher needs: the draft, its sign-off, whether it was taught."""
    keep = [x.strip() for x in v.split(',') if x.strip() and not x.strip().startswith('grade read')]
    return ', '.join(keep)


def load(course, unit_urls):
    """{unit n: [section, ...]} for a course with written days; each section holds its days, in order."""
    root = COURSES / course
    if not root.is_dir():
        return {}
    rows = days_csv(course)
    off = held(course)
    out = {}
    for folder in sorted(p for p in root.iterdir() if p.is_dir() and FOLDER.match(p.name)):
        un, sn = (int(x) for x in FOLDER.match(folder.name).groups())
        if un not in unit_urls or '%d.%d' % (un, sn) in off:
            continue
        url = '%ssection-%d/' % (unit_urls[un], sn)
        built = LESSONS / course / folder.name
        days = []
        for md in sorted(folder.glob('d[0-9][0-9][0-9].md')):
            n = int(DAY.match(md.name).group(1))
            h, title = head(md)
            r = rows.get(str(n), {})
            stem = md.stem
            views = {}
            for vid, _, suffix in VIEWS:
                if suffix:
                    views[vid] = body(built / ('%s-%s.html' % (stem, suffix)))
            views['large'] = body(built / ('%s-student-large.html' % stem))
            for v in ('student', 'large', 'project'):
                views[v] = STATUS.sub('', views[v])
            for v in views:
                views[v] = MD_NAME.sub('', views[v])
            if views['teach']:   # the day header above the tabs already says the title, day and version
                views['teach'] = re.sub(r'^\s*<h1>.*?</h1>\s*<p>Teacher page</p>', '', views['teach'], flags=re.S)
                views['teach'] = INTERNAL_ROWS.sub('', views['teach'])
            days.append(dict(n=n, stem=stem, title=re.sub(r'^Day \d+:\s*', '', title), anchor='day-%d' % n,
                             url=url + '#day-%d' % n, goal=r.get('goal', ''), kind=KIND.get(r.get('kind', ''), r.get('kind', '')),
                             codes=[c for c in re.split(r'[;\s]+', r.get('codes', '')) if c],
                             version=version_label(h.get('version', '')), materials=MD_NAME.sub('', h.get('materials', '')),
                             print_line=MD_NAME.sub('', h.get('print', '')), views=views,
                             exit=(built / ('%s-exit.html' % stem)).exists(),
                             built=bool(views['teach'])))
        if not days:   # a section folder with plans or sheets but no day yet
            continue
        sheets = []
        if built.is_dir():
            for f in sorted(built.glob('*.html')):
                if not DAY_FILE.match(f.name):
                    key = bool(re.search(r'(^|-)(?:answer-)?keys?(-|\.html$)', f.name)) and f.name != 'keys-student.html'   # key-x, teacher-key-x, x-keys; a sheet about keys is not one
                    cut = not key and child_copy(f.read_text(encoding='utf-8'))[1]
                    sheets.append(dict(file=f.name, title=title_of(f), key=key, src=f,
                                       teacher_copy=f.name[:-5] + '-teacher.html' if cut else None))
        out.setdefault(un, []).append(dict(n=sn, unit=un, folder=folder.name, url=url, days=days, sheets=sheets,
                                           built=built))
    for un in out:
        for s in out[un]:
            files = {x['file'][:-5].replace('-student', ''): x for x in s['sheets']}
            def sheet_link(m, s=s, files=files):
                x = files.get(m.group(2))
                if x and not x['key']:
                    return '<a href="%sprint/%s">%s</a>' % (s['url'], x['file'], html.escape(x['title']))
                return m.group(2).replace('-', ' ')   # a sheet with no page of its own: its name, in words
            for d in s['days']:
                for v in d['views']:
                    d['views'][v] = MD_REF.sub(sheet_link, d['views'][v])
                d['print_line'] = MD_REF.sub(lambda m: m.group(2).replace('-', ' '), d['print_line'])
                d['materials'] = MD_REF.sub(lambda m: m.group(2).replace('-', ' '), d['materials'])   # the printables the day's print line names, matched by file name
                d['sheets'] = [x for x in s['sheets'] if x['file'][:-5].replace('-student', '') in d['print_line']
                               or x['file'][:-5].replace('key-', '') in d['print_line']]
    return out


def link_days(sections):
    """Previous and next day across sections, in course day order."""
    flat = sorted((d for ss in sections.values() for s in ss for d in s['days']), key=lambda d: d['n'])
    for i, d in enumerate(flat):
        d['prev'] = flat[i - 1] if i else None
        d['next'] = flat[i + 1] if i + 1 < len(flat) else None
    return flat


def copy_printables(dist, section):
    """The section's printables, and each day's student page, large print and exit tickets, as files under print/."""
    dest = Path(dist) / section['url'].strip('/') / 'print'
    dest.mkdir(parents=True, exist_ok=True)
    n = 0
    for x in section['sheets']:
        text = x['src'].read_text(encoding='utf-8')
        if not x['key'] and x.get('teacher_copy'):
            (dest / x['teacher_copy']).write_text(text, encoding='utf-8')
            text = child_copy(text)[0]
            n += 1
        (dest / x['file']).write_text(STATUS.sub('', text) if not x['key'] else text, encoding='utf-8')
        n += 1
    for d in section['days']:
        for suffix in ('student', 'student-large', 'exit', 'key'):
            f = section['built'] / ('%s-%s.html' % (d['stem'], suffix))
            if f.exists():
                text = f.read_text(encoding='utf-8')
                (dest / f.name).write_text(text if suffix == 'key' else STATUS.sub('', text), encoding='utf-8')
                n += 1
    return n


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    course = argv[0]
    secs = load(course, {n: '/courses/%s/unit-%d/' % (course, n) for n in range(1, 40)})
    for un in sorted(secs):
        for s in secs[un]:
            print('unit %d section %d: %d days, %d sheets' % (un, s['n'], len(s['days']), len(s['sheets'])))
            for d in s['days']:
                have = [v for v, t in d['views'].items() if t]
                print('  day %d %s: %s' % (d['n'], d['title'], ', '.join(have) or 'not built (run lesson.py build)'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
