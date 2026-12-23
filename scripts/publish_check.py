"""What a reader would see wrong on a published or printed page of a course (job J1, 2026-12-22).

    python -X utf8 scripts/publish_check.py <course> [...]   the pages of these courses
    python -X utf8 scripts/publish_check.py                  every course with a written day
    python -X utf8 scripts/publish_check.py --self-test

For each written day: the published page (front_office_docs) and the printed pages (lesson.py), built into a temporary
folder. For each piece of a section: its printed pages. For each unit and section plan: its published page. It fails on

    - a question the source names whose words are not on the published page
    - "Ask." with no question after it
    - a bracket with nothing in it, left when an id was taken out
    - a layout code ({small}), a [[mark]] or an item label ("item X1a") that shows
    - a drawing's shape outside its picture, or a drawing that lost shapes
    - an answer printed with its question on a student page
    - no page looked at at all
"""
import contextlib
import html
import io
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import lesson  # noqa: E402

NOT_WORDS = re.compile(r'<(style|script|svg|pre|code)\b.*?</\1>|<!--.*?-->', re.S)
END = r'(?:<strong>Ask\b|</p>(?!\s*<[uo]l>)(?!\s*<p>(?:(?!</p>).)*\?(?:\s|</\w+>)*(?:<strong>\[(?:(?!</p>).)*\]</strong>\s*)?</p>)|</li>|</td>|<br|\Z)'
FAULTS = (('"Ask." with no question', re.compile(r'<strong>Ask\.?</strong>[\s.]*(?=%s)' % END)),
          ('empty bracket', re.compile(r'\((?!(?:and|or)\))(?=[^()]*(?:and|or|,\s*,))\s*(?:(?:and|or)\b|[,;:]|\s)+\)|\(\s+(?:and|or)\b[^()]*\)')),
          ('layout code', re.compile(r'\{(?:sketch|work|small|tall)\}')),
          ('question mark left as a code', re.compile(r'\[\[[^\]]*\]\]')),
          ('item label for a question', re.compile(r'\bitem <strong>[A-Z]+\d')))
LOOSE = re.compile(r'</svg>\s*(?:</?p>\s*)*<(?:rect|circle|line|path|text|polygon|polyline|ellipse|g)\b')
ANSWER = re.compile(r'<strong>\[[^\]]+\]</strong>')


def plain(s):
    s = re.sub(r'<(?:style|svg)\b.*?</(?:style|svg)>', ' ', s, flags=re.S)
    return re.sub(r'[^a-z0-9]+', ' ', html.unescape(re.sub(r'<[^>]+>|\*\*', ' ', s)).lower()).strip()


def page_faults(page, source='', student=False):
    """[(what, where)] for one page; `source` is the text its drawings came from."""
    out, text = [], NOT_WORDS.sub('', page)
    for name, rx in FAULTS:
        out += [(name, re.sub(r'\s+', ' ', text[max(0, m.start() - 40):m.end() + 20])) for m in rx.finditer(text)]
    out += [('shape outside its picture', m[0][-30:]) for m in LOOSE.finditer(page)]
    was, now = lesson.shapes_in(source), lesson.shapes_in(page)
    if now < was:
        out.append(('drawing lost shapes', '%d of %d left' % (now, was)))
    if student:
        out += [('answer on a student page', m[0]) for m in ANSWER.finditer(text)]
    return out


def lost(source, page, items):
    """The questions the source names whose words (the first eight) are not on its page."""
    words = plain(page)
    ids = dict.fromkeys(r for k, r in re.findall(r'\[\[(?:([a-z]+):)?([A-Za-z0-9-]+)\]\]', source) if not k)
    return [r for r in ids if r in items and ' '.join(plain(items[r]['stem']).split()[:8]) not in words]


def published(course, fod):
    """(label, source, page) for each written day and each unit and section plan of a course."""
    import plan_facts
    for p in sorted((ROOT / 'courses' / course).glob('u*/d[0-9][0-9][0-9].md')):
        yield p, p.read_text(encoding='utf-8'), fod.day_doc(p)['h']
    d = ROOT / 'docs' / 'courses' / course
    for p in sorted(d.glob('s[0-9][0-9].md')) + sorted(d.glob('u[0-9][0-9]-*.md')):
        yield p, plan_facts.read(p), fod.doc_html(p)[2]


def printed(course, tmp):
    """(source file, source, built page, is it a student's) for each day and piece of a course."""
    lesson.OUT = Path(tmp)
    items, days, parts, errors, wrongs = lesson.load(course)
    rows = {r['day'] for r in days}
    out = lesson.OUT / course
    for p in sorted((ROOT / 'courses' / course).glob('u*/*.md')):
        day = re.match(r'd\d{3}$', p.stem)
        d = lesson.parse(p) if day else lesson.parse_piece(p)
        if d is None or day and d['head'].get('day') not in rows:
            continue                                  # no header or no plan row: lesson.py check fails it
        if not day and d['head']['piece'] == 'sheet' and not lesson.preset(d['head']):
            continue                                  # names no generator preset: lesson.py check fails it too
        if day:
            lesson.build_day(d, course, items, days, parts, errors, wrongs, False)
        else:
            lesson.build_piece(d, items, wrongs, errors)
        for f in sorted((out / p.parent.name).glob('*.html')):
            student = bool(re.search(r'-(?:student|student-large|exit)\.html$', f.name))
            source = d['student'] if day and f.name.endswith('-student.html') else '' if day else d['body']
            if not day and d['head']['piece'] in ('facts', 'check'):
                source = ''                           # its page and key each print a part of it
            yield p, source, f.read_text(encoding='utf-8'), student
            f.unlink()


def check(courses):
    import front_office as fo                         # sets the shared list of internal words
    import front_office_docs as fod
    n = {'published': 0, 'printed': 0}
    bad = []
    for c in courses:
        if not fo.BLIND.search(c):
            for p, source, page in published(c, fod):
                n['published'] += 1
                lab = p.relative_to(ROOT).as_posix()
                drawn = re.sub(r'<!--.*?-->', '', source, flags=re.S) if p.name.startswith('d') else ''
                bad += ['%s: %s: %s' % (lab, k, w) for k, w in page_faults(page, drawn)]
                if p.name.startswith('d'):
                    bad += ['%s: question missing: %s' % (lab, r) for r in lost(source, page, fod.items_for(p, c))]
        with tempfile.TemporaryDirectory(prefix='publish-') as tmp:
            for p, source, page, student in printed(c, tmp):
                n['printed'] += 1
                bad += ['%s, printed: %s: %s' % (p.relative_to(ROOT).as_posix(), k, w)
                        for k, w in page_faults(page, source, student)]
    for b in bad:
        print('FAIL', b)
    if not n['printed']:
        bad.append('')
        print('FAIL publish check: it looked at no page')
    print('publish check: %d published pages, %d printed pages, %d fault(s)' % (n['published'], n['printed'], len(bad)))
    return 1 if bad else 0


def self_test():
    kinds = lambda page, **k: [x for x, _ in page_faults(page, **k)]
    assert kinds('<p><strong>Ask.</strong> <strong>Ask.</strong></p>') == ['"Ask." with no question'] * 2
    assert not kinds('<p><strong>Ask.</strong></p> <ul> <li>How many?</li></ul>')      # the list holds the questions
    assert kinds('<p><strong>Ask.</strong> How many?</p>') == []
    # the question may stand in the next paragraph; one that asks nothing there is still a fault (library K day 18)
    assert kinds('<p><strong>Ask.</strong></p> <p><span class="q">What does the koala do?</span></p>') == []
    assert kinds('<p><strong>Ask.</strong></p> <p>What does it eat? <strong>[Leaves. Accept a phrase.]</strong></p>') == []
    assert kinds('<p><strong>Ask.</strong></p> <p>Read the page once.</p> <p>Why?</p>') == ['"Ask." with no question']
    assert kinds('<p>panels ( and -sum) back</p>') == ['empty bracket']
    assert kinds('<p>f(x) (and so on) () [ ] tick ( , ) a (or) b</p>') == []
    assert kinds('<p>{small}</p><style>p{margin:0}</style>') == ['layout code']
    assert kinds('<p>Read [[s01-X1]]</p>') == ['question mark left as a code']
    assert kinds('<p>Read item <strong>X1a</strong> once</p>') == ['item label for a question']
    assert kinds('<svg></svg><rect/>') == ['shape outside its picture']
    assert kinds('<svg></svg>', source='<svg><rect/></svg>') == ['drawing lost shapes']
    assert kinds('<p>2 + 2 <strong>[4]</strong></p>', student=True) == ['answer on a student page']
    assert lost('Read [[a-1]] and [[steps:a-2]].', '<p>Read How many are left?</p>',
                {'a-1': {'stem': 'How many are left?'}, 'a-2': {'stem': 'Why?'}}) == []
    assert lost('Read [[a-1]].', '<p>Read.</p>', {'a-1': {'stem': 'How many are left?'}}) == ['a-1']
    two = {'a-1': {'stem': 'How many?'}, 'a-2': {'stem': 'Draw 3 +'}}
    assert lesson.one_stop('Item: [[a-1]]. Then [[a-2]]. [[a-1]]...', two) == 'Item: [[a-1]] Then [[a-2]]. [[a-1]]...'
    said = io.StringIO()                              # kept off the output, where the gate would read its FAIL as ours
    with contextlib.redirect_stdout(said):
        assert check([]) == 1                         # looking at nothing is a failure
    assert 'FAIL publish check: it looked at no page' in said.getvalue()
    import front_office                               # noqa: F401
    import front_office_docs as fod
    day = ('Read [[s01-X1]] once. **Ask.** [[s01-X1]]\n\nReturn day 1\'s s01-X1, please.\n\nWork [[s01-X1]] {small}\n\n'
           'Show [[steps:s01-X1]].\n\n## Student page\n\n[[s01-X1]]\n\n{work}\n')
    text, kept = fod.hold(day, {'s01-X1': {'item_id': 's01-X1', 'stem': 'How many?', 'answer': '7', 'check': 'fix',
                                           'steps': 'Seven'}})
    page = fod.put_back(fod.to_html(fod.clean_markdown(text)), kept)
    assert plain(page).count('how many') == 5 and page.count('fo-box') == 2 and kinds(page) == [], page
    assert '7' not in page and 'Seven' not in page and 'the worked steps' in page, page
    print('publish_check.py self-test: ok')
    return 0


def main(a):
    if a[:1] == ['--self-test']:
        return self_test()
    if any(x.startswith('-') for x in a):
        print(__doc__)
        return 2
    return check(a or sorted({p.parent.parent.name for p in lesson.day_files()}))


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
