"""The "Invented for practice" label on made-up cases, kept to teacher pages in kindergarten to grade 2 and in math.

A child of five to eight does not need the label printed on the page: the teacher says it, and the teacher page shows
it. The source files keep the label. The builds take it off the pages children see:

    lesson.py put()          the student, large print, exit and display files of those courses
    lesson.py header_table() the teacher page names each page the label came off ("Invented for practice" row)
    front_office.py          the student page part of those courses' day documents

Only the label itself goes. A direction to an adult that quotes it (Say "Invented for practice.") stays as written.
In math of any grade the label goes too: every story problem is made up and nothing turns on it. The other courses of
grades 3 and up keep it, because there a student weighs a source, a data table or a map as evidence, and pages mix real
figures with invented ones.

    python -X utf8 scripts/practice_label.py --self-test
    python -X utf8 scripts/practice_label.py list          files that print the label, by course, those that keep it last
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHILD_FILE = re.compile(r'-(?:student|student-large|exit|display)\.html$')
CORE = r'invented for practice(?: by Curio Class)?'
ANY = re.compile(CORE, re.I)
QUOTE = '"“”\'‘’'
GONE = '\x00'   # stands where a label was until the elements it leaves empty are gone (never one that was empty before)
WRAP = re.compile(r'<(h1|p|small|em|strong|b|i|div|span)\b[^>]*>\s*%s\s*</\1>' % GONE)
STEPS = [
    (re.compile(r'\s*\(%s\.?\)' % CORE, re.I), GONE),
    # a sentence that only carries the label: "This card is invented for practice."
    (re.compile(r'(?:(?<=^)|(?<=[>.!?:]\s)|(?<=[>\n]))(?:This|These|The|All|Every|Both)(?: [\w-]+){0,4} (?:is|are) %s\.\s*'
                % CORE), GONE),
    # a tail on a credit or heading line: "Day 39 · Invented for practice", "Curio Class original, invented for practice."
    (re.compile(r'(?:\s|&nbsp;|&#160;)*(?:[·|,]|&middot;)(?:\s|&nbsp;)*%s(?=\s*(?:[.,:;<)]|$))' % CORE, re.I | re.M), GONE),
    # alone on its line, in any case: "<br/> invented for practice <div"
    (re.compile(r'(?:(?<=>)|(?<=\n))[ \t]*%s\.?[ \t]*(?=<|\n|$)' % CORE, re.I), GONE),
]
# the label as its own sentence, or opening one: "Invented for practice. A caption says", "Invented for practice: a club"
LEAD = re.compile(r'(?<![%s])(?<!quot;)(?<!the words )I%s\s*(?:[.:,]\s*|(?=<|$))(?![%s])([a-z]?)' % (QUOTE, CORE[1:], QUOTE))

# the words a hover or a screen reader gives for a picture or a blank: title="Invented for practice. Share 54 cards"
SPOKEN = re.compile(r'((?:title|alt|aria-label)=")%s\s*(?:[.:,]\s*|(?="))([a-z]?)' % CORE, re.I)


def strip(text):
    """The page's HTML without the label. Text with no label comes back unchanged."""
    if not ANY.search(text):
        return text
    for rx, to in STEPS:
        text = rx.sub(to, text)
    text = SPOKEN.sub(lambda m: m[1] + m[2].upper(), text)
    text = LEAD.sub(lambda m: GONE + m[1].upper(), text)
    while WRAP.search(text):   # an element that held only the label goes with it
        text = WRAP.sub(GONE, text)
    text = text.replace(GONE, '')
    return re.sub(r'<title>\s*</title>', '<title>Practice page</title>', text)   # a sheet titled only by the label


def young(grade):
    return grade is not None and grade <= 2


def teacher_only(course, grade):
    """Does this course (its slug or folder name) keep the label to teacher pages?"""
    return young(grade) or bool(re.match(r'math-|algebra-|geometry|precalculus|pre-calculus|statistics|calculus', course))


def child_page(path, text, grade, course=''):
    """What put() writes: a child's page of a K to 2 or math course loses the label, anything else is unchanged."""
    return strip(text) if CHILD_FILE.search(Path(path).name) and teacher_only(course, grade) else text


def self_test():
    for a, b in [
        ('<p>Invented for practice.</p><p>Circle the dot.</p>', '<p>Circle the dot.</p>'),
        ('<p><em>Invented for practice.</em></p><p>Go.</p>', '<p>Go.</p>'),
        ('<p>Invented for practice. A caption says hi.</p>', '<p>A caption says hi.</p>'),
        ('<p>Invented for practice: a class picnic.</p>', '<p>A class picnic.</p>'),
        ('<div style="x">Day 39 · Invented for practice</div>', '<div style="x">Day 39</div>'),
        ('<div>Name ____ &nbsp; Invented for practice</div>', '<div>Name ____ &nbsp; </div>'),
        ('<p>Ned goes home. (invented for practice)</p>', '<p>Ned goes home.</p>'),
        ('<p>Curio Class original, 2026, invented for practice.</p>', '<p>Curio Class original, 2026.</p>'),
        ('<svg></svg>\ninvented for practice\n<div>x</div>', '<svg></svg>\n\n<div>x</div>'),
        ('<p>Day 52 story 1, invented for practice: Rin had 9.</p>', '<p>Day 52 story 1: Rin had 9.</p>'),
        ('<title>Invented for practice</title><h1>Invented for practice</h1><p>Go.</p>', '<title>Practice page</title><p>Go.</p>'),
        ('<p>This card is invented for practice. Look.</p>', '<p>Look.</p>'),
        ('<p>Say "Invented for practice." Begin.</p>', '<p>Say "Invented for practice." Begin.</p>'),
        ('<p>Say “Invented for practice” first.</p>', '<p>Say “Invented for practice” first.</p>'),
        ('<p>Say &quot;Invented for practice.&quot; Begin.</p>', '<p>Say &quot;Invented for practice.&quot; Begin.</p>'),
        ('<span title="Invented for practice. share 5 cards">x</span>', '<span title="Share 5 cards">x</span>'),
        ('<p></p><p>No label here.</p>', '<p></p><p>No label here.</p>'),
        ('<p>Invented for practice.</p><p>A <span class="blank"></span></p>', '<p>A <span class="blank"></span></p>'),
    ]:
        assert strip(a) == b, (a, strip(a), b)
    page = '<p>Invented for practice.</p><p>Go.</p>'
    assert child_page('d001-student.html', page, 0) == '<p>Go.</p>'
    assert child_page('d001-exit.html', page, 2) == '<p>Go.</p>'
    for name, g in [('d001-teacher.html', 0), ('d001-key.html', 1), ('d001-student.html', 3), ('d001-student.html', None)]:
        assert child_page(name, page, g, 'science-grade-3') == page, (name, g)
    assert child_page('d001-student.html', page, 3, 'math-grade-3') == '<p>Go.</p>'
    assert child_page('d001-teacher.html', page, 3, 'math-grade-3') == page
    print('practice_label.py self-test: ok')
    return 0


def listing():
    import lesson
    rows = {}
    for p in sorted((ROOT / 'courses').glob('*/u*/*.md')):
        if ANY.search(p.read_text(encoding='utf-8')):
            rows.setdefault(p.parent.parent.name, []).append(p)
    for c in sorted(rows, key=lambda c: (not teacher_only(c, lesson.grade(c)), c)):
        print('%-50s %5d files%s' % (c, len(rows[c]), ' (off child pages)' if teacher_only(c, lesson.grade(c)) else ''))
    print(sum(map(len, rows.values())), 'files')
    return 0


if __name__ == '__main__':
    sys.exit(self_test() if '--self-test' in sys.argv else listing() if 'list' in sys.argv else (print(__doc__), 2)[1])
