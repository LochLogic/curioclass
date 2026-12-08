"""The site's one full credits list (Lemay, 2026-12-08, Desk q-closeout-1 and the credits card: "only the large list
in one place", placed as a generated Credits section on the License page, /license/#credits).

    python -X utf8 scripts/credits.py            print the list as text (what the License page will show)
    python -X utf8 scripts/credits.py --self-test

Nothing here is hand-kept. The list is built at every site build from the records that already exist:
- base texts: the table in docs/sources/BASE-TEXTS.md ("Base texts"), the works Curio Class adapts, with their creators
  and licences (the name appears only as a credit, never as an endorsement);
- courses: every course shown on the site (course_pages.SHOWN_COURSES), the rows of data/plans/<course>/sources.csv
  whose rights are an open licence or public domain (rows marked "ours" or "paraphrase only" put nothing of anyone
  else's on a page, so they are not credits); each course gets an anchor, /license/#credits-<course>, which its
  course page and day credit lines can point to;
- tools: each built tool's tool.json `sources` and `third_party`;
- pictures: site/assets/research/CREDITS.json (the research cards' photographs).
Day pages keep their own short credit line beside the material (CC BY asks for credit where the work is used); this
list is the full record they point to.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / 'docs' / 'sources' / 'BASE-TEXTS.md'
PLANS = ROOT / 'data' / 'plans'
TOOLS = ROOT / 'tools'
RESEARCH = ROOT / 'site' / 'assets' / 'research' / 'CREDITS.json'

LICENCE = re.compile(r'(CC BY(?:-SA)? \d\.\d(?: US)?|public domain|Open Government Licence v3\.0)', re.I)
SKIP_RIGHTS = re.compile(r'^\s*(ours|paraphrase only)', re.I)


def licence_of(text):
    m = LICENCE.search(text or '')
    if not m:
        return ''
    s = m.group(1)
    return 'Public domain' if s.lower() == 'public domain' else s


def base_texts(path=BASE):
    """[{work, use, licence}] from the 'Base texts' table, in the file's order."""
    out, on = [], False
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith('## '):
            on = line.strip() == '## Base texts'
            continue
        if not on or not line.startswith('|') or line.startswith('|---') or line.startswith('| Subject'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 3:
            continue
        work = re.sub(r',?\s*adopted \d{4}-\d{2}-\d{2}.*$', '', cells[1])   # internal adoption notes stay off the page
        work = re.sub(r'\s*\([^)]*Desk[^)]*\)', '', work).strip()
        out.append(dict(work=work, use=cells[0], licence=licence_of(cells[2])))
    return out


def shown_courses():
    sys.path.insert(0, str(ROOT / 'scripts'))
    try:
        import course_pages
        return sorted(course_pages.SHOWN_COURSES)
    except Exception:
        return []


def course_rows(course):
    p = PLANS / course / 'sources.csv'
    if not p.exists():
        return []
    rows = []
    for r in csv.DictReader(p.open(encoding='utf-8')):
        rights = r.get('rights') or ''
        if not rights.strip() or SKIP_RIGHTS.match(rights):
            continue
        rows.append(dict(title=r.get('title', ''), author=r.get('author', ''), date=r.get('date', ''),
                         url=r.get('url', ''), licence=licence_of(rights) or rights.split(';')[0].strip()))
    rows.sort(key=lambda x: (x['title'].lower(), x['author'].lower()))
    return rows


def tool_rows():
    out = []
    for f in sorted(TOOLS.glob('*/tool.json')):
        try:
            d = json.loads(f.read_text(encoding='utf-8'))
        except ValueError:
            continue
        items = [s for s in (d.get('sources') or []) + (d.get('third_party') or []) if s]
        if items:
            out.append(dict(id=f.parent.name, items=items))
    return out


def picture_rows(path=RESEARCH):
    if not path.exists():
        return []
    d = json.loads(path.read_text(encoding='utf-8'))
    return [dict(title=v.get('title', k), author=v.get('author', ''), credit=v.get('credit', ''),
                 licence=v.get('license', ''), url=v.get('source', '')) for k, v in sorted(d.items())]


def build(courses=None):
    courses = shown_courses() if courses is None else courses
    return dict(base=base_texts(), courses=[dict(id=c, rows=course_rows(c)) for c in courses],
                tools=tool_rows(), pictures=picture_rows())


def text(c):
    lines = ['Base texts (%d)' % len(c['base'])]
    lines += ['  %s: %s (%s)' % (b['work'], b['licence'] or '?', b['use']) for b in c['base']]
    for co in c['courses']:
        lines.append('Course %s (%d)' % (co['id'], len(co['rows'])))
    lines.append('Tools with credits: %d' % len(c['tools']))
    lines.append('Pictures: %d' % len(c['pictures']))
    return '\n'.join(lines)


def self_test():
    ok = True

    def check(name, cond):
        nonlocal ok
        print(('ok   ' if cond else 'FAIL ') + name)
        ok = ok and cond
    check('licence: CC BY 4.0', licence_of('2017 edition, CC BY 4.0') == 'CC BY 4.0')
    check('licence: public domain', licence_of('public domain unless noted') == 'Public domain')
    check('licence: OGL', licence_of('UK Open Government Licence v3.0 "unless"') == 'Open Government Licence v3.0')
    b = base_texts()
    check('base texts parsed', len(b) >= 10 and all(x['work'] and x['use'] for x in b))
    check('every base text has a licence', all(x['licence'] for x in b))
    check('no internal notes in a work name', not any('Desk' in x['work'] or 'adopted' in x['work'] for x in b))
    check('Illustrative Mathematics listed', any('Illustrative Mathematics' in x['work'] for x in b))
    rows = course_rows('science-grade-3')
    check('course rows skip ours and paraphrase-only', all(not SKIP_RIGHTS.match(r['licence']) for r in rows))
    check('course rows found for a written course', len(rows) > 0)
    check('tools listed', len(tool_rows()) > 0)
    return ok


def main(a):
    if a[:1] == ['--self-test']:
        return 0 if self_test() else 1
    print(text(build()))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
