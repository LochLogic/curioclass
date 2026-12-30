r"""The Front Office and Show Your Work: the whole curriculum, top to bottom, for leaders (DRAFT, Cory 2026-11-17).

    python -X utf8 scripts/front_office.py check          build into a scratch folder and run the copy checks
    python -X utf8 scripts/front_office.py build [DIR]    write the pages into DIR (default: CURIO_DIST or dist/)
    python scripts/build_site.py                          also builds them, inside every whole-site build

Writes /front-office/ (the map, one page), /front-office/show-your-work/ (the method, one page),
/front-office/data/<subject>.json and <subject>-ladder.json, and through scripts/front_office_docs.py one
docs/<course>/course.json plus one docs/<course>/u<NN>.json per unit with documents (docs/SITE-DESIGN.md). Every
course, unit, section and day opens in the map's reader from that data, so no page is made per layer.

A DRAFT: noindex, out of the sitemap and search, linked only from the site footer (2026-11-19). Who did the work is never said either way
(no tool or model names, no "expert" or "teacher" readers implied); the checks are described, not the checkers.

Reads: data/plans/frames.csv and the frames (through course_pages.load, which already drops planning language),
data/progressions/<subject>.csv, data/plans/<course>/days.csv (day, unit, section, kind, goal only),
docs/courses/<course>/ (which layers exist), courses/<course>/ (days written), data/plans/flow-results.csv
(review summaries, cleaned below). Never reads the blind paths (docs/courses/math-4/, data/plans/math-4/, ela-6).
"""
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import course_pages as cp  # noqa: E402
import day_pages  # noqa: E402
import front_office_docs as fod  # noqa: E402
import practice_label  # noqa: E402

from pathlib import Path
ROOT = Path(cp.ROOT)
BLIND = re.compile(r'math-4|ela-6')
import subjects  # noqa: E402  one home for subject ids (consolidation 4.H)
PROG_FILE = {s: s for s, _, _ in cp.ALL_SUBJECTS}   # subject id -> progression file name (every subject, 2026-12-11)
# Words that must never reach these pages: who did the work, and internal machinery.
# "AI" alone is not on the list since every subject came in (2026-12-11): computer science teaches it. What stays out is
# a claim that AI wrote or checked something.
FORBIDDEN = re.compile(r'\b(?:(?:written|drafted|generated|read|checked|reviewed|made)\s+(?:by|with)\s+(?:an?\s+)?(?:AI|A\.I\.)|'
                       r'(?:AI|A\.I\.)[- ](?:written|drafted|reviewed|checked)|Claude|Codex|GPT|Sonnet|Opus|Haiku|Gemini|agents?|model(?:s)? (?:wrote|read)|'
                       r'LLM|Cory|Sara|Desk|card q-|later\.csv|BASELINE)\b|\.md\b|\.csv\b|—|\bCurio\b(?! Class)')
STRAND_LABEL = {}
fod.FORBIDDEN = FORBIDDEN


def clean_goal(g):
    s = cp.plain(g or '')
    s = re.sub(r'\s*\((?:[^()]*(?:\.md|\.csv|card q-|Desk|L\d\d)[^()]*)\)', '', s)
    s = re.sub(r'\b[a-z]{2,4}\d{0,2}-[a-z0-9-]+\b', '', s)          # skill ids like ss5-revolution-causes
    s = re.sub(r'\s{2,}', ' ', s).strip(' ,;')
    if FORBIDDEN.search(s):
        return ''
    return s[:1].upper() + s[1:]


def review_summary(text):
    """A flow-results line, cleaned for the public: counts kept, readers unnamed, anything internal dropped."""
    s = re.sub(r'Expert (\d+) findings?, Codex (\d+)(?: \(overlapping\))?',
               lambda m: 'Two separate reads raised %s and %s findings' % (m.group(1), m.group(2)), text)
    s = re.sub(r'Expert (\d+) findings?', r'The first read raised \1 findings', s)
    s = re.sub(r'Codex (\d+) findings?', r'a second read raised \1', s)
    out = []
    for x in re.split(r'(?<=[.!?])\s+', s):
        x = re.sub(r'\s*\([^()]*(?:Desk|card|\.md|\.csv|L\d+)[^()]*\)', '', x)
        if re.match(r'(?:To Cory|Nothing (?:new )?for Cory|Old grade 4)', x) or FORBIDDEN.search(x):
            continue
        out.append(x.strip())
    return ' '.join(x for x in out if x)


def layer_status(slug):
    d = ROOT / 'docs' / 'courses' / slug
    units = sorted(d.glob('s[0-9][0-9].md')) if d.is_dir() else []
    days_dir = ROOT / 'courses' / slug
    written = sorted({p.stem for p in days_dir.glob('*/d[0-9][0-9][0-9].md')}) if days_dir.is_dir() else []
    return dict(frame=(d / 'frame.md').exists(), scope=(d / 'scope-and-sequence.md').exists(), unit_plans=len(units),
                written=[int(w[1:]) for w in written])


def days_for(slug):
    p = ROOT / 'data' / 'plans' / slug / 'days.csv'
    if BLIND.search(slug) or not p.exists():
        return []
    out, last_unit = [], 1
    for r in sorted(csv.DictReader(open(p, encoding='utf-8')), key=lambda r: int(r['day']) if r['day'].isdigit() else 0):
        if not r['day'].isdigit():
            continue
        if (r['stretch'] or '').isdigit():
            last_unit = int(r['stretch'])
            out.append(dict(d=int(r['day']), u=last_unit, s=r['unit'], k=r['kind'], g=clean_goal(r['goal'])))
        else:   # a course-level check day ("C"): shown after the unit it follows
            out.append(dict(d=int(r['day']), u=last_unit, s='Course-level check', k='Check', g=clean_goal(r['goal'])))
    return out


def progressions(subject):
    p = ROOT / 'data' / 'progressions' / ('%s.csv' % PROG_FILE[subject])
    rows = list(csv.DictReader(open(p, encoding='utf-8')))
    grades = cp.GRADE_ORDER
    strands = defaultdict(Counter)
    for r in rows:
        strands[r['strand']][r['grade']] += 1
    name = {'mu': 'Music', 'va': 'Visual art', 'th': 'Theater', 'da': 'Dance', 'ma': 'Media arts'} if subject == 'arts' else {}
    return dict(skills=len(rows), grades=grades,
                strands=[dict(name=name.get(k) or k.replace('-', ' ').capitalize(), by_grade=[v.get(g, 0) for g in grades])
                         for k, v in sorted(strands.items(), key=lambda kv: -sum(kv[1].values()))])


# The parts of a frame's "What students learn" cell, as the Front Office shows them (2026-12-12, Lemay: make it
# readable for every reader without rewriting the frames). First match wins; any other label stays in the main part.
PARTS = [
    ('out', r'out|limits?|leave-out note'),
    ('check', r'end-of-unit.*|mid-unit assessment|end-of-unit assessment|evidence|showing|ends?'),
    ('home', r'family activity|carry it out'),
    ('earlier', r'retrieval.*|opening retrievals?|retrieval opening|review|revisited.*'),
    ('words', r'words'),
    ('materials', r'tools|curio class writes|(?:provisional )?cost.*|free path|once-a-week path|short path'),
]
DROP_LABEL = {'out', 'limits', 'limit', 'words', 'tools', 'review', 'retrieval', 'retrieval only', 'evidence',
              'end-of-unit evidence', 'end-of-unit', 'family activity'}   # the part's heading already says it
LABEL = re.compile(r'^([A-Z][A-Za-z0-9 ,\'()-]{1,48}?):\s+(.+)$', re.S)
CODE = re.compile(r'^[A-Z]{2,5}:[A-Za-z]{2}\d[\w.]*:\s')
SENT = re.compile(r'(?<=[.!?])\s+(?=[A-Z"(“])')


def learn_parts(text):
    """[[part, [segment, ...]], ...]: 'learn' first, then the parts above in order. A labelled sentence starts a
    segment (its label kept unless the part's heading says the same); sentences with no label join the segment
    before them, so an evidence rule that runs on for a few sentences stays together."""
    parts, cur = {}, 'learn'
    for s in SENT.split((text or '').strip()):
        if cur == 'learn' and CODE.match(s):         # an arts or SEL id leads its own sentence: a segment of its own
            parts.setdefault('learn', []).append(s)
            continue
        if re.match(r'Retriev(?:e|es|al)\b', s):    # "Retrieve grade 2 halves ... inside day 92."
            parts.setdefault('earlier', []).append(s)
            continue
        m = LABEL.match(s)
        if m:
            lab = m.group(1).strip().lower()
            key = next((k for k, rx in PARTS if re.fullmatch(rx, lab)), None)
            if key:
                cur = key
            elif cur != 'learn' and not re.match(r'(?:session|group|part|step|day|week)\b', lab):
                parts[cur][-1] += ' ' + s       # a label-like phrase inside a run-on part
                continue
            else:
                cur = 'learn' if key is None and re.match(r'(?:session|group|part|step)\b', lab) else cur
            parts.setdefault(cur, []).append(m.group(2) if lab in DROP_LABEL else s)
        elif parts.get(cur):
            parts[cur][-1] += ' ' + s
        else:
            parts.setdefault(cur, []).append(s)
    order = ['learn'] + [k for k, _ in PARTS]
    # a labelled step of the main part ("Session 3 (make): ...; ...") stays one paragraph: its semicolons are clauses
    return [[k, [[x] if k == 'learn' and LABEL.match(x) else items(x) for x in parts[k]]] for k in order if parts.get(k)]


def items(seg):
    """A segment that is a list of three or more topics joined by top-level semicolons, as its items; else [seg]."""
    out, depth, start = [], 0, 0
    for i, ch in enumerate(seg):
        depth += ch in '([' and 1 or (ch in ')]' and -1 or 0)
        if ch == ';' and depth == 0:
            out.append(seg[start:i].strip())
            start = i + 1
    out.append(seg[start:].strip())
    out = [x for x in out if x]
    return out if len(out) >= 3 else [seg]


def stage(st, shown):
    """One plain word on where a course stands, for the Front Office's soft badge (2026-12-11, Lemay: work in
    progress may show, but gently)."""
    if shown:
        return 'live'
    if st['written'] and st['written'] >= max(1, st['planned']):
        return 'written'
    if st['written']:
        return 'writing'
    return 'planned' if st['scope'] else 'outlined'


def tidy_docs(docdir, course, have):
    """After course_docs has written a course: take out the plans of held sections (data/plans/holds.csv; their days
    were never passed in), and in K to 2 and math take the "Invented for practice" label off each day's student page."""
    slug, off = course['slug'], day_pages.held(course['slug'])
    quiet = practice_label.teacher_only(slug, 0 if all(g in ('K', '1', '2') for g in cp.band_grades(course['grade'])) else None)
    if not (off or quiet):
        return
    for n, u in have['units'].items():
        p = docdir / slug / ('u%02d.json' % n)
        if not p.exists():
            continue
        text = p.read_text(encoding='utf-8')
        doc = json.loads(text)
        for sid in off & set(doc['sections']):
            del doc['sections'][sid]
            u['sections'].remove(sid)
        for d in doc['days'].values() if quiet else ():
            teach, mark, child = d['h'].partition('<h2>Student page</h2>')
            d['h'] = teach + mark + practice_label.strip(child)
        new = json.dumps(doc, ensure_ascii=False, separators=(',', ':'))
        if new != text:
            p.write_text(new, encoding='utf-8')


def build_data(docdir=None, only=None):
    """`only`: a set of course slugs, so a test need not render every course."""
    courses = [c for c in cp.load(every=True) if only is None or c['slug'] in only]
    out = {}
    totals = Counter()
    for subj, label, color in cp.ALL_SUBJECTS:
        cs = []
        for c in [c for c in courses if c['subject'] == subj]:
            st = layer_status(c['slug'])
            off = day_pages.held(c['slug'])
            hidden = {d['d'] for d in days_for(c['slug']) if d['s'] in off}
            days = [d for d in days_for(c['slug']) if d['d'] not in hidden]
            st['written'] = [d for d in st['written'] if d not in hidden]
            written = set(st['written'])
            have = fod.course_docs(ROOT, c['slug'], days, docdir) if docdir and not BLIND.search(c['slug']) else None
            if have:
                tidy_docs(docdir, c, have)
            hu = (have or {}).get('units', {})
            by_unit = defaultdict(lambda: defaultdict(list))
            for d in days:
                by_unit[d['u']][d['s']].append(dict(d=d['d'], k=d['k'], g=d['g'], w=d['d'] in written))
            units = []
            for u in c['units']:
                secs = by_unit.get(u['n'], {})
                hx = hu.get(u['n'], {})
                units.append(dict(n=u['n'], t=u['title'], q=u['question'], days=u['days'],
                                  plan=hx.get('plan', False), sp=hx.get('sections', []),
                                  weeks=list(u['weeks']) if u['weeks'] else None, learn=u['learn'],
                                  lp=learn_parts(u['learn']), why=u['why'],
                                  std=[s['code'] for s in u['standards']],
                                  checks=[x['label'] for x in u['checks']],
                                  sections=[dict(id=k, days=v) for k, v in sorted(
                                      secs.items(), key=lambda kv: kv[1][0]['d'])]))
            n_sections = sum(1 for u in units for s in u['sections'] if s['id'] != 'Course-level check')
            plan_state = ('written' if subj == 'social-studies' else 'outlined') if st['unit_plans'] else 'none'
            status = dict(frame=st['frame'], scope=st['scope'], unit_plans=st['unit_plans'], unit_state=plan_state,
                          sections=n_sections, planned=len(days), written=len(st['written']))
            cs.append(dict(slug=c['slug'], t=c['title'], g=c['grade'], gs=cp.band_grades(c['grade']), term=c['term'],
                           days=c['days'], stage=stage(status, c['shown']), url=c['url'] if c['shown'] else None,
                           n_units=c['n_units'], lede=c['lede'], shape=c['shape'],
                           before=[x['slug'] for x in c['before']], after=[x['slug'] for x in c['after']],
                           docs=dict(frame=bool(have and have['frame']), scope=bool(have and have['scope'])),
                           status=status,
                           units=units))
            totals['courses'] += 1
            totals['frames'] += st['frame']
            totals['scopes'] += st['scope']
            totals['units'] += c['n_units']
            totals['unit_plans'] += st['unit_plans']
            totals['unit_written'] += st['unit_plans'] if plan_state == 'written' else 0
            totals['sections'] += n_sections
            totals['days'] += len(days)
            totals['written'] += len(st['written'])
        prog = progressions(subj)
        if docdir:
            rows = list(csv.DictReader(open(ROOT / 'data' / 'progressions' / ('%s.csv' % PROG_FILE[subj]),
                                            encoding='utf-8')))
            (docdir.parent / 'data' / ('%s-ladder.json' % subj)).write_text(json.dumps(
                fod.ladder(rows, cp.GRADE_ORDER), ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
        totals['skills'] += prog['skills']
        out[subj] = dict(subject=subj, label=label, color=color, progressions=prog, courses=cs)
    if only is None:         # "of N courses" counts every active course, so one with no frame yet is not left out of N
        with open(ROOT / 'data' / 'plans' / 'course-list.csv', encoding='utf-8', newline='') as f:
            totals['courses'] = sum(r['status'] == 'active' for r in csv.DictReader(f))
    return out, totals


def reviews():
    rows = list(csv.DictReader(open(ROOT / 'data' / 'plans' / 'flow-results.csv', encoding='utf-8')))
    names = {c['slug']: c['title'] for c in cp.load()}
    groups = defaultdict(list)
    for r in rows:
        kind, _, what = r['node'].partition(':')
        text = review_summary(r['result'])
        if not text:
            continue
        if kind == 'prog-review':
            title = 'All four subjects together' if what == 'all' else cp.SUBJECT_LABEL.get(
                what if what != 'english-language-arts' else 'ela', what.replace('-', ' ').title())
            groups['Progressions'].append(dict(t=title, s=text))
        elif kind == 'frame':
            groups['Course frames'].append(dict(t=names.get(what, what), s=text))
    for v in groups.values():
        v.sort(key=lambda x: x['t'])
    return [dict(layer=k, items=groups[k]) for k in ['Progressions', 'Course frames'] if groups.get(k)]


def base_texts():
    """The base texts and the open references, with their licenses (docs/sources/BASE-TEXTS.md)."""
    by = 'https://creativecommons.org/licenses/by/4.0/'
    return [
        dict(name='Illustrative Mathematics K-12 Math', ed='1st edition, 2019 to 2021', lic='CC BY 4.0', url=by,
             use='Math, kindergarten to grade 8, Algebra I, Geometry and Algebra II'),
        dict(name='OpenSciEd Middle School', ed='2022 standard units', lic='CC BY 4.0', url=by,
             use='Science, grades 6 to 8'),
        dict(name='EL Education K-5 Language Arts Curriculum', ed='2017 edition', lic='CC BY 4.0', url=by,
             use='English language arts, kindergarten to grade 5'),
        dict(name='OpenStax, Precalculus', ed='1st edition', lic='CC BY 4.0', url=by, use='Precalculus'),
        dict(name='OpenStax, Statistics and Introductory Statistics', ed='2020 and 1st edition', lic='CC BY 4.0',
             url=by, use='Statistics'),
        dict(name='Online Statistics Education (David M. Lane, project leader)', ed='Online edition',
             lic='Public domain', url='', use='Statistics, where the main text leaves a gap'),
        dict(name='Dale Hoffman, Contemporary Calculus', ed='2016 archive edition', lic='CC BY 3.0 US',
             url='https://creativecommons.org/licenses/by/3.0/us/', use='Calculus'),
        dict(name='Steven Earle, Physical Geology', ed='2nd edition, 2019', lic='CC BY 4.0', url=by,
             use='Earth and Space Science, units 1 to 4 and 7'),
        dict(name='OpenStax, Astronomy', ed='1st edition', lic='CC BY 4.0', url=by,
             use='Earth and Space Science, units 8 and 9'),
        dict(name='JetStream, An Online School for Weather (National Weather Service)', ed='Online lessons',
             lic='Public domain', url='', use='Earth and Space Science, units 5 to 7'),
        dict(name='Emily P. Harris, Introduction to Environmental Sciences and Sustainability', ed='2023',
             lic='CC BY 4.0', url=by, use='Environmental Science'),
    ]


def grade_map(data):
    """{grade: [course rows]} for the year map: every course a grade takes, its units and course-level checks on the
    school calendar's weeks (data/plans/calendar.csv, frame.calendar_rows). A band course sits under the grade of
    each of its years; a high school arts level sits under grade 8 + its level (level 1 in grade 9)."""
    info = {c['slug']: (subj, c) for subj, d in data.items() for c in d['courses']}
    out = defaultdict(dict)
    with open(ROOT / 'data' / 'plans' / 'calendar.csv', encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        if r['course'] not in info:
            continue
        subj, c = info[r['course']]
        g = r['grade']
        lv = re.match(r'9-12 Level (\d)', g)
        if lv:
            g = str(8 + int(lv.group(1)))
        if g not in cp.GRADE_ORDER:
            continue
        row = out[g].setdefault(r['course'], dict(c=r['course'], s=subj, t=c['t'], st=c['stage'], lv=lv.group(1) if lv else '',
                                                  u=[], k=[]))
        w = [int(r['first_week']), int(r['last_week'])]
        if r['kind'] == 'unit':
            n = int(r['unit'])
            u = next((x for x in c['units'] if x['n'] == n), None)
            row['u'].append([n, u['t'] if u else r['label']] + w)
        elif r['kind'] == 'check':
            row['k'].append(w)
    order = [s for s, _, _ in cp.ALL_SUBJECTS]
    return {g: sorted(out[g].values(), key=lambda x: (order.index(x['s']), x['t'])) for g in cp.GRADE_ORDER if g in out}


def standards_index(data):
    """{code: {s: subject, g: [grades], d: what it asks (the skill ladder's first note), u: [[course, unit]], on:
    [codes it builds on], to: [codes that build on it]}} from the skill ladders and the course frames' units."""
    out = {}
    def entry(code, subj):
        return out.setdefault(code, dict(s=subj, g=[], d='', u=[], on=[], to=[]))
    for subj, d in data.items():
        p = ROOT / 'data' / 'progressions' / ('%s.csv' % PROG_FILE[subj])
        if p.exists():
            rows = list(csv.DictReader(open(p, encoding='utf-8')))
            by_id = {r['skill_id']: r for r in rows}
            for r in rows:
                codes = [x.strip() for x in re.split(r';\s*', r['standard'] or '') if x.strip()]
                pre = [x.strip() for i in re.split(r'[;,]\s*', r['assumes'] or '') if i.strip() in by_id
                       for x in re.split(r';\s*', by_id[i.strip()]['standard'] or '') if x.strip()]
                for code in codes:
                    e = entry(code, subj)
                    if r['grade'] not in e['g']:
                        e['g'].append(r['grade'])
                    if not e['d']:
                        note = fod.clean_text(r['notes'] or '')
                        e['d'] = '' if FORBIDDEN.search(note) else re.split(r'(?<=[.!?])\s+', note)[0][:220]
                    for x in pre:
                        if x != code and x not in e['on']:
                            e['on'].append(x)
                        b = entry(x, subj)
                        if code != x and code not in b['to']:
                            b['to'].append(code)
        for c in d['courses']:
            for u in c['units']:
                for code in u['std']:
                    e = entry(code, subj)
                    if [c['slug'], u['n']] not in e['u']:
                        e['u'].append([c['slug'], u['n']])
    return {k: v for k, v in out.items() if v['g'] or v['u']}


def build(dist, env=None, render=None):
    from pathlib import Path
    dist = Path(dist)
    ddir = dist / 'front-office' / 'data'
    ddir.mkdir(parents=True, exist_ok=True)
    data, totals = build_data(dist / 'front-office' / 'docs')
    for subj, d in data.items():
        (ddir / ('%s.json' % subj)).write_text(json.dumps(d, separators=(',', ':'), ensure_ascii=False),
                                               encoding='utf-8')
    for name, obj in (('grades', grade_map(data)), ('standards', standards_index(data))):
        (ddir / ('%s.json' % name)).write_text(json.dumps(obj, separators=(',', ':'), ensure_ascii=False), encoding='utf-8')
    subjects = [dict(id=s, label=l, color=c, courses=len(data[s]['courses']), core=s in cp.SUBJECT_LABEL,
                     skills=data[s]['progressions']['skills']) for s, l, c in cp.ALL_SUBJECTS]
    # One hash of every document: the page asks for /front-office/docs/...?v=<hash>, so the Worker and browsers may
    # cache each document for a year and a new build is never served stale (worker/index.js, scripts/sync_media.py).
    import hashlib
    h = hashlib.sha1()
    for p in sorted((dist / 'front-office' / 'docs').rglob('*.json')):
        h.update(p.relative_to(dist).as_posix().encode())
        h.update(p.read_bytes())
    ctx = dict(totals=dict(totals), subjects=subjects, reviews=reviews(), base_texts=base_texts(), docv=h.hexdigest()[:12])
    if render is None:
        env = env or cp.make_env()
        out = dist / 'front-office'
        for tpl, path in [('front-office/index.html', '/front-office/'),
                          ('front-office/show-your-work.html', '/front-office/show-your-work/')]:
            p = dist / path.strip('/') / 'index.html'
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(env.get_template(tpl).render(path=path, **ctx), encoding='utf-8')
    else:
        render('front-office/index.html', '/front-office/', index=False, **ctx)
        render('front-office/show-your-work.html', '/front-office/show-your-work/', index=False, **ctx)
    return totals


# A question's own words are course content: a desk to measure, the agents of a source. Only those two words are let
# by, and only inside the span that marks a question (front_office_docs.question).
QUESTION = re.compile(r'<span class=\\"fo-q\\">.*?</span>', re.S)


def ask_words(m):
    return re.sub(r'\b(?:Desk|agents?)\b', '', m[0])


def check(dist):
    totals = build(dist)
    bad = []
    for p in sorted((dist / 'front-office').rglob('*')):
        if p.is_file():
            text = p.read_text(encoding='utf-8')
            visible = re.sub(r'<script\b.*?</script>|<style\b.*?</style>', '', text, flags=re.S)
            for m in FORBIDDEN.finditer(visible if p.suffix == '.html' else QUESTION.sub(ask_words, text)):
                bad.append('%s: %r' % (p.relative_to(dist), text[max(0, m.start() - 40):m.end() + 40]))
    n = sum(1 for p in (dist / 'front-office').rglob('*') if p.is_file())
    print('front office: %d files; %s' % (n, dict(totals)))
    for b in bad[:40]:
        print('FAIL', b)
    return 1 if bad else 0


def self_test():
    """A held section and its days are in no public file, and no K to 2 student page prints the practice label."""
    import tempfile
    root = Path(tempfile.mkdtemp(prefix='front-office-'))
    with open(ROOT / 'data' / 'plans' / 'holds.csv', encoding='utf-8') as f:
        holds = list(csv.DictReader(f))
    (root / 'front-office' / 'data').mkdir(parents=True)
    data, _ = build_data(root / 'front-office' / 'docs', {'math-grade-1'} | {r['course'] for r in holds})
    courses = {c['slug']: c for s in data.values() for c in s['courses']}
    for r in holds:
        c, un = courses[r['course']], int(r['section'].split('.')[0])
        u = next(u for u in c['units'] if u['n'] == un)
        assert r['section'] not in u['sp'] + [s['id'] for s in u['sections']], 'the map lists held %s' % r
        doc = json.loads((root / 'front-office' / 'docs' / r['course'] / ('u%02d.json' % un)).read_text(encoding='utf-8'))
        gone = {p.stem[1:].lstrip('0') for p in (ROOT / 'courses' / r['course']).glob(
            'u%02d-%s/d[0-9][0-9][0-9].md' % (un, r['section'].split('.')[1]))}
        assert r['section'] not in doc['sections'] and not gone & set(doc['days']), 'the reader holds held %s' % r
    seen = 0
    for c in courses.values():
        if all(g in ('K', '1', '2') for g in cp.band_grades(c['g'])):
            for p in (root / 'front-office' / 'docs' / c['slug']).glob('u*.json'):
                for n, d in json.loads(p.read_text(encoding='utf-8'))['days'].items():
                    child = d['h'].partition('<h2>Student page</h2>')[2]
                    seen += bool(child)
                    assert not re.search(r'(?<!["“])Invented for practice\.', child), 'label on %s day %s' % (c['slug'], n)
    assert seen, 'no K to 2 student page was looked at'
    print('front_office.py self-test: ok (%d held sections, %d K to 2 student pages)' % (len(holds), seen))
    return 0


def main(argv):
    from pathlib import Path
    if '--self-test' in argv:
        return self_test()
    cmd = argv[1] if len(argv) > 1 else 'check'
    if cmd == 'build':
        dist = Path(argv[2] if len(argv) > 2 else os.environ.get('CURIO_DIST', ROOT / 'dist'))
        print(dict(build(dist)))
        return 0
    import tempfile
    return check(Path(tempfile.mkdtemp(prefix='front-office-')))


if __name__ == '__main__':
    sys.exit(main(sys.argv))
