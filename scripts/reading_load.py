"""Count how many words one student reads in each written lesson day, against the course's daily cap. Report only:
it never fails, never changes a page and never un-stamps (later.csv L302).

    python -X utf8 scripts/reading_load.py                    every course: one line a course, then the totals
    python -X utf8 scripts/reading_load.py --course <course>  one course, with its worst five days
    python -X utf8 scripts/reading_load.py --worst            every course, each with its worst five days
    python -X utf8 scripts/reading_load.py --day <course>/u08-1/d123     one day, piece by piece, with the reason
    python -X utf8 scripts/reading_load.py --csv out.csv      also write a row for every day
    python -X utf8 scripts/reading_load.py --self-test

Why: the cap in DEFAULTS.md covers everything one student reads in a day, but lesson.py counts only the student page
and its questions. Sheets, cards, slips and the exit ticket can push a day over unseen. Pages do not always say who
reads what, so each day gets two numbers. LOW is only what the files show every student reading alone. HIGH is
everything printed for students that day. Low above the cap: surely over. Only high above it: maybe over. A third
number between them, IN HAND, is low plus what every student is given new that day but hears read aloud.

The rules, in the order they are used:

1. Words are counted as lesson.py counts them (words(), stem_words(), defaults_cap()): no ids, blanks, markup or bare
   numbers. The self-test compares the two.
2. The day's pieces are the files its header names in leans_on. Nothing else is looked for.
3. Left out of every number: keys, openers, class records, family and home sheets, art notes, scripts, and any piece
   whose header, title or first lines say it is the teacher's; the At home block; HTML comments; picture descriptions;
   spoken and spare questions; sheets named only for a child who was absent or lost a page; a piece marked for other
   days by its name or title, unless today's page names it.
4. A piece with "Day N" parts counts only today's part. The lines before the first part are in high only.
5. A sentence of four words or more is counted once a day, so a question printed on the page and again on a slip, or
   a slip printed four to a sheet, is read once.
6. The student page and its questions are in high, and in low except for:
   a. everything, when the page says all print is read aloud, or in kindergarten to grade 2 when it says
      aloud, or tells the teacher to read, at all, or when each student reads only some rows, or when the page is not handed out;
   b. the questions, when the page says all questions, prompts or directions are read aloud;
   c. one part, when a sentence with "aloud" names it, when the teacher reads each question of that part, when it is
      used only if something fails, or when it is a cut master and each student gets one strip.
7. The exit ticket (the day's exit rows in items.csv, paper or unmarked) is in high. It is in low unless the teacher
   reads it or the grade is 2 or below. Of more than three exit slips, low holds only the longest.
8. A sheet is in low only when all of these hold: the materials line, print line or materials.csv gives it to each
   student; today's page names it; this is the first day that uses it; nothing says it is read aloud, in the sheet, by
   its name or in the part of the day that uses it; if no part of the day names it, the teacher reads nothing that day;
   nothing near its name or in its title makes it a choice, a route, a repair, a retry, a support, an extra, an assigned
   branch or a shared copy; it is in one language. Otherwise it is in high only. So low is often too small.
9. Reading passages (a texts/ folder) are in high only and have their own column: a page seldom says whether the class
   reads one alone, in pairs or aloud. Only the passage counts, not its notes, and never more than 120 words for each
   minute of the day.
10. In kindergarten to grade 2, cards and read-aloud pieces (piece: story) are in high only. They hold the teacher's
    words and picture notes as well as the children's.

What it cannot see: how many of a sheet's parts one student reads, a text in a trade book, a screen or an HTML sheet,
a sheet the header does not name, and a read-aloud the page does not call one.
"""
import csv
import html
import re
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COURSES = ROOT / 'courses'
CORE = ('math', 'ela', 'science', 'social-studies')
CAP = 350                                        # lesson.py CAP_STUDENT
REF = re.compile(r'\[\[([A-Za-z0-9-]+)\]\]')
MARKS = re.compile(r'\[\[(?:steps|note|fig):[A-Za-z0-9-]+\]\]')
DAY_FILE = re.compile(r'd\d{3}$')
WHEN = 'when it exists:'

TEACHER_NAME = re.compile(r'(?:^|-)(?:key|keys|opener|guide|script|scripts|roster|administration|lookfors)(?:-|$)|art-spec')
HOME_NAME = re.compile(r'(?:^|-)(?:family|home|leave)(?:-|$)')
TEACHER_TEXT = re.compile(r'teacher.only|teacher.s? (?:copy|key|index|record|sheet|page|notes?)|private (?:teacher|record|class)'
                          r'|class record|for the teacher|the teacher reads (?:this|these)|children do not read', re.I)
RECORD_NAME = re.compile(r'(?:^|-)(?:records?|log|roster|grid)(?:-|$)')
EXIT_NAME = re.compile(r'(?:exit|ticket|slip|x\d|e\d)')
STUDENT = re.compile(r'\b(?:per|each|every|for each)\s+(?:\w+\s+)?(?:student|child|reader|writer|learner|seat)\b|'
                     r'\bstudents? each\b|\bper (?:student|child)\b', re.I)
SHARED = re.compile(r'\b(?:per|each|every|one a|for the|by)\s+(?:\w+\s+)?(?:pair|group|table|trio|class|room|teacher|station|team'
                    r'|lane|family|three|two|four)\b|\bshared\b|\bdisplay\b|\bpost\b|\bon the (?:board|wall)\b|\bproject\b|\bteacher\b', re.I)
LABEL = re.compile(r'\b(Per|For each|For the|Each|Teacher|Class|Room|Group|Pair|Student)\b[^:.;]{0,40}:')
MAYBE = re.compile(r'\b(?:repairs?|revision|starred|second try|try again|retry|retries|redo|reteach|support|supports|optional|extra|extension|extend|challenge|choose'
                   r'|choice|chosen|choices|assigned|routes?|either|alternative|alternate|one of|reserve[ds]?|if|only for|only to'
                   r'|small group|half the class|flagged|faster|larger?.print|versions?|needed|reuse[ds]?|ready students)\b', re.I)
ASSIGNED = re.compile(r'\bone assigned\b|\b(?:only|just) the (?:assigned|matching)\b|\b(?:for each choice|per path)\b', re.I)
MISSED = re.compile(r'\b(?:absent|absence|makeups?|make-ups?|recovery|replace(?:s|ment)?|spares?|lost)\b', re.I)
ALOUD = re.compile(r'\baloud\b|\bread-aloud\b|\bno independent reading\b', re.I)
ALL = r'\bread (?:all|every|each)\b(?! (?:new|untaught|hard|source|invented))[^.\n]{0,40}?\b'
ALL_PRINT = re.compile(ALL + r'(?:print|printed words?|words?|text|labels?|lines?)\b[^.\n]{0,40}?\baloud\b|'
                       r'\bread (?:everything|all of it)\b[^.\n]{0,20}\baloud\b|(?:^|[.?!]\s+)read aloud\.|'
                       r'\bstudent page\b[^.\n]{0,30}\band read it aloud\b', re.I | re.M)
ALL_ASKS = re.compile(r'(?:^|[.?!]\s+)read neutrally\.|' + ALL.replace('read', '(?:read|ask)') + r'(?:prompts?|questions?|items?|directions)\b[^.\n]{0,40}?\b(?:aloud|neutrally)\b|'
                      r'(?:^|[.?!:”"]\s+)read (?:all|every|each)(?: the)? (?:prompts?|questions?|items?|directions)\b|'
                      r'\bread (?:the |adult |matching |lines |and |directions, |directions |headings, |common |labels ){0,6}(?:prompts|questions|directions)\b[^.\n]{0,40}?'
                      r'\b(?:aloud|neutrally)\b', re.I | re.M)
BY_TEACHER = re.compile(r'(?:^|[.?!:”"\]]\s+|\bthen |\band )read\b(?![^.\n]*\b(?:alone|silently|independently)\b)', re.I | re.M)
READS = re.compile(r'(?:^|[.?!:”"\]]\s+|\bthen |\band )read\b[^.\n]*\b(?:aloud|neutrally|twice)\b|\bread[^.\n]{0,80}\baloud\b', re.I | re.M)
BROAD = re.compile(r'(?:^|[.?!:”"\]]\s+|\bthen |\band )(?:re)?read\b(?![^.:\n]*\b(?:alone|silently|independently)\b)[^.\n]{0,50}?'
                   r'\b(?:each|every|all|directions|questions|items?|prompts?|cues?|panels?|cards?|guide|script|verbatim|\d+ (?:through|to) \d+)\b',
                   re.I | re.M)
CUT = re.compile(r'\bcut master\b|\bonly your (?:assigned|own) (?:strip|card|slip|case|row|panel)\b', re.I)
NO_PAGE = re.compile(r'\bdo not (?:distribute|hand out|print|give out)\b[^.\n]{0,30}\bstudent page\b', re.I)
ROWS = re.compile(r'\b(?:only|just) (?:their|your|the assigned|his or her|its) (?:own )?(?:row|case|card|column|panel|strip)s?\b|'
                  r'\bassigned (?:row|case|slip|panel)\b|\bread your \w+ only\b|\bgive each (?:row|table|group) one\b', re.I)
ONLY_IF = re.compile(r'\buse (?:this |it )?only (?:when|if)\b|\bonly if\b|\bif (?:a|the) live\b', re.I)
SPANISH = re.compile(r'\b(?:el|los|las|una|para|que|con|del|su|es)\b', re.I)
SMALL = set('a an the and or of in on to for from with by is are it its your you i we my this that one'.split())
ALONE = re.compile(r'\b(?:each|every|everyone|students?|child|children|readers?|pairs?|partners?|alone|silently|quietly)\b', re.I)
DAY_MARK = re.compile(r'^\s*(#{1,6}\s*|\*\*\s*)?(?:For )?Days?\s+(\d+)((?:\s*(?:,|and|to|or|&|-)\s*(?:day\s*)?\d+)*)\b', re.I)


# ------------------------------------------------------------------ words, as lesson.py counts them
def clean(md):
    md = REF.sub(' ', MARKS.sub(' ', md))
    md = re.sub(r'<(style|script)\b[^>]*>.*?</\1\s*>', ' ', md, flags=re.S | re.I)
    md = re.sub(r'<!--.*?-->|</?[A-Za-z][^<>]*>', ' ', md, flags=re.S)
    return re.sub(r'_{2,}|\{sketch\}|\{work\}|\{small\}|\{tall\}|^\|[-| ]+\|$|[#*|>`]', ' ', md, flags=re.M)


def words(md):
    return sum(1 for w in clean(md).split() if re.search(r'[A-Za-z]', w))


def cap_of(course):
    p = ROOT / 'docs' / 'courses' / course / 'DEFAULTS.md'
    m = re.search(r'[Ss]tudent page[^.]*?(\d+) words', p.read_text(encoding='utf-8')) if p.exists() else None
    return int(m[1]) if m else CAP


def stem(i):
    s = (i.get('stem') or '').strip()
    return s[1:-1] if s.startswith('"') and s.endswith('"') and s.count('"') == 2 else s


def fresh(text, seen):
    """Words of `text`, a sentence of four words or more counted only the first time it is seen today (rule 5)."""
    text = re.sub(r'<(style|script)\b[^>]*>.*?</\1\s*>|<!--.*?-->', ' ', text, flags=re.S | re.I)
    text = re.sub(r'</?(?:p|div|td|th|tr|li|h\d|br|table|text|ul|ol|section|hr)\b[^<>]*>', '\n', text, flags=re.I)
    text = re.sub(r'</?[A-Za-z][^<>]*>', ' ', text)                                # a tag may run over many lines
    text = re.sub(r'\*\*Item [^*]*\*\*|\bs\d\d?-[A-Z]\w*(?:-\w+)*', ' ', text)      # item ids are not reading
    n = 0
    for s in re.split(r'\n|(?<=[.?!:])\s+|\|', text):
        w = words(s)
        if w >= 4:
            k = re.sub(r'\W+', ' ', html.unescape(clean(s))).strip().lower()
            if k in seen:
                continue
            seen.add(k)
        n += w
    return n


# ------------------------------------------------------------------ files
def rows(course, name):
    p = ROOT / 'data' / 'plans' / course / (name + '.csv')
    if not p.exists():
        return []
    with open(p, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def split_head(t):
    m = re.match(r'---\n(.*?)\n---\n(.*)', t, re.S)
    if not m:
        return {}, t
    return {k.strip(): v.strip() for k, _, v in (ln.partition(':') for ln in m[1].splitlines())}, m[2]


@lru_cache(None)
def piece(path):
    p = ROOT / path
    if not p.is_file():
        return None
    head, body = split_head(p.read_text(encoding='utf-8'))
    t = re.search(r'^# (.+)$', re.sub(r'<!--.*?-->', ' ', body, flags=re.S), re.M)
    return dict(path=path, stem=p.stem, head=head, body=body, title=t[1].strip() if t else p.stem)


def leans(head):
    out = []
    for x in head.get('leans_on', '').split(';'):
        x = x.strip()
        if x.lower().startswith(WHEN):
            x = x[len(WHEN):].strip()
        if x.startswith('courses/') and x.endswith('.md') and not DAY_FILE.search(x[:-3]):
            out.append(x)
    return list(dict.fromkeys(out))


@lru_cache(None)
def unit_days(folder):
    return [int(p.stem[1:]) for p in (ROOT / folder).glob('d[0-9][0-9][0-9].md')]


def span(first, rest):
    """The days "64 to 68" or "64, 65 and 67" name."""
    nums, out = re.findall(r'(to|-|,|and|or|&)?\s*(?:day\s*)?(\d+)', rest, re.I), {int(first)}
    last = int(first)
    for how, n in nums:
        n = int(n)
        out |= set(range(last, n + 1)) if how.lower() in ('to', '-') and 0 < n - last < 60 else {n}
        last = n
    return out


def own_days(pc):
    """The days a piece's title or file name marks it for, or an empty set."""
    m = re.search(r'\bDays?\s+(\d+)((?:\s*(?:,|and|to|or|&|-)\s*\d+)*)', pc['title'], re.I)
    if m:
        return span(m[1], m[2])
    near = unit_days(str(Path(pc['path']).parent.as_posix()))
    nums = [int(n) for n in re.findall(r'(?<![A-Za-z0-9])[a-z]?(\d{1,3})(?![0-9])', pc['stem'])]
    nums = [n for n in nums if near and min(near) <= n <= max(near)]
    if len(nums) == 2 and nums[0] < nums[1] and re.search(r'%d-(?:to-)?0*%d' % tuple(nums), pc['stem']):
        return set(range(nums[0], nums[1] + 1))
    return set(nums)


def todays(body, day):
    """(today's part, the lines before the first "Day N" part). A piece with no day parts is all today's."""
    lead, mine, keep, level, seen = [], [], False, 0, False
    for ln in body.splitlines():
        h = re.match(r'(#{1,6})\s', ln)
        m = DAY_MARK.match(ln)
        if m and (not h or len(h[1]) > 1):
            seen, keep = True, day in span(m[2], m[3])
            level = len(h[1]) if h else 7
        elif seen and h and len(h[1]) <= level:
            keep, level = len(h[1]) < level or level == 7, len(h[1])      # a part with no day in its name is shared
        (mine if keep else lead if not seen else []).append(ln)
    return ('\n'.join(mine), '\n'.join(lead)) if seen else (body, '')


def passage(body):
    """The words of a reading text: between its markers, or under "## Text", without the picture notes (rule 9)."""
    m = re.search(r'<!-- reading-text:start -->(.*?)<!-- reading-text:end -->', body, re.S) or \
        re.search(r'^## (?:The )?(?:Text|Passage|Poem|Story|Scene)\b[^\n]*\n(.*?)(?=^## |\Z)', body, re.M | re.S)
    return no_pictures(m[1] if m else re.split(r'^## (?:Sources|Notes|Rights|Credit)', body, flags=re.M)[0])


def no_pictures(t):
    return re.sub(r'^\W*(?:Pictures?|Drawing|Drawing style[^:]*|Art)\b[^\n:]{0,20}:.*$|\*Picture:[^*]*\*', ' ', t, flags=re.M | re.I)


# ------------------------------------------------------------------ who a piece is for
def names(pc):
    """The ways a day page may name a piece: its file name, its whole title, and the title's first part."""
    t = re.sub(r'[*_`]', '', pc['title'])
    out = {pc['stem'] + '.md', pc['stem'], t}
    last = t.split(', ')[-1]                       # "Course Check 3, part D" is "part D" on the page
    out |= {last} if re.match(r'(?:part|sheet|form|day) \w+$', last) else set()
    for cut in (r'\s*\|.*', r'\s*\(.*', r'\s*[,:].*', r'\s*[.?!].*'):
        out.add(re.sub(cut, '', t))
    bare = re.sub(r' (?:packet|sheet|page|slip|cards?)$', '', t, flags=re.I)         # "Voyage packet" is "Voyage" in talk
    out |= {bare} if ' ' in bare else set()
    out |= {x.strip() for x in t.split('|') if not re.search(r'invented|unit \d|section \d', x, re.I)}
    return sorted((x for x in out if len(x) > 3 or x == pc['stem'] and '-' in x), key=len, reverse=True)


def mask(text, pcs):
    """The text with each piece's name replaced by a token, so its own punctuation does not split a sentence."""
    todo = sorted(((n, k) for k, pc in enumerate(pcs) for n in names(pc)), key=lambda x: -len(x[0]))
    for n, k in todo:
        one = ' ' not in n and '-' not in n and '.' not in n
        text = re.sub(r'(?:courses/[\w/-]*/)?(?<![\w-])%s(?:\.md)?(?![\w-])' % re.escape(n).replace(r'\ ', r'\s+'),
                      '\u00ab%d\u00bb' % k, text, flags=0 if one else re.I)
    return text


def near(text, k):
    """Each sentence of a masked text that names piece k, its bracketed asides left out, and the words before the name."""
    tok = '\u00ab%d\u00bb' % k
    for s in re.split(r'(?<=[.?!])\s+|\n', text):
        if tok in s:
            s = re.sub(r'\((?![^)]*\u00ab%d\u00bb)[^)]*\)' % k, ' ', s)
            if tok in s:
                yield s, s.split(tok)[0]


def owner(s, before):
    """student, shared or '' from one sentence: the last "Per x:" label before the name wins."""
    labs = [m for m in LABEL.finditer(before)]
    colon = re.findall(r'([^:;.]+):', before)
    if colon and SHARED.search(colon[-1]) and not STUDENT.search(colon[-1]):
        return 'shared'
    if labs:
        t = labs[-1][0]
        return 'student' if re.search(r'student|child|reader|writer|learner|each:', t, re.I) else 'shared'
    a, b = STUDENT.search(s), SHARED.search(s)
    if a and not b:
        return 'student'
    if a and b:                                  # both in one sentence: the clause that holds the name decides
        part = re.split(r'[;,]', before)[-1] + re.split(r'[;,]', s[len(before):])[0]
        if STUDENT.search(part) and not SHARED.search(part):
            return 'student'
        return 'both'
    return 'shared' if b else ''


def is_teacher(pc):
    h, top = pc['head'], pc['title'] + ' ' + ' '.join(pc['body'].split())[:260]
    if h.get('piece') in ('record', 'opener', 'family') or h.get('audience', '').lower() in ('teacher', 'family', 'home'):
        return 'teacher or home piece'
    if pc['stem'] != 'keys' and TEACHER_NAME.search(pc['stem']) or HOME_NAME.search(pc['stem']):
        return 'teacher or home by name'
    if TEACHER_TEXT.search(top) or re.search(r'teacher (?:copy|only)', h.get('teacher_note', ''), re.I):
        return 'says it is the teacher\u2019s'
    return ''


# ------------------------------------------------------------------ one day
def read_day(path):
    head, body = split_head(path.read_text(encoding='utf-8'))
    teacher, _, student = body.partition('\n## Student page\n')
    teacher = re.sub(r'^### (?:At home|Credit|Tomorrow)\n.*?(?=^### |\Z)', '', teacher, flags=re.M | re.S)
    ex = re.findall(r'^#### \d+ min\. Exit.*?\n(.*?)(?=^#### |^### |\Z)', teacher, re.M | re.S | re.I)
    mins = sum(int(m) for m in re.findall(r'^#### (\d+) min\.', teacher, re.M))
    return dict(path=path, head=head, teacher=teacher, student=student, exit='\n'.join(ex), minutes=mins,
                day=int(path.stem[1:]))


class Course:
    def __init__(self, name):
        self.name, self.cap = name, cap_of(name)
        self.items = rows(name, 'items')
        self.byid = {i['item_id']: i for i in self.items}
        self.mats = rows(name, 'materials')
        fr = {r['course']: r for r in rows_at('data/plans/frames.csv')}.get(name, {})
        self.subject = fr.get('subject') or re.sub(r'-\d+$', '', name)
        g = re.match(r'K|\d+', fr.get('grade') or re.sub(r'.*-', '', name))
        self.grade = 0 if not g or g[0] == 'K' else int(g[0])
        self.days = [read_day(p) for p in sorted((COURSES / name).glob('u*/d[0-9][0-9][0-9].md'))]
        self.first = {}
        for d in sorted(self.days, key=lambda d: d['day']):
            for x in leans(d['head']):
                self.first.setdefault(x, d['day'])

    def ask(self, text):
        return REF.sub(lambda m: '\n' + stem(self.byid[m[1]]) + '\n' if m[1] in self.byid else ' ', text)


def rows_at(rel):
    with open(ROOT / rel, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def verdict(c, d, pcs, k, masked):
    """('low' | 'high' | 'out', why) for piece k of the day (rules 3, 8, 9 and 10)."""
    pc, day = pcs[k], d['day']
    why = is_teacher(pc)
    if why:
        return 'out', why
    lists, prose = masked
    said = list(near(lists, k))
    told = list(near(prose, k))
    other = own_days(pc)
    if other and day not in other and not said and not told:
        return 'out', 'marked for another day'
    if any(MISSED.search(s) for s, _ in said) and all(MISSED.search(s) or not owner(s, b) for s, b in said) \
            or MISSED.search(pc['title'] + ' ' + pc['stem'].replace('-', ' ')):
        return 'out', 'only for an absent child or a lost page'
    if '/texts/' in pc['path']:
        return 'high', 'reading passage'
    who = {owner(s, b) for s, b in said} - {''}
    row = [r for r in c.mats if str(day) in (r.get('used_days') or '').split() and
           re.search(r'(?<![\w-])%s\.md' % re.escape(pc['stem']), (r.get('note') or '') + ' ' + r['material'])]
    row = row or [r for r in c.mats if str(day) in (r.get('used_days') or '').split() and
                  r['material'].strip().lower() == pc['title'].lower()]
    if not who:
        who = {'student' if r.get('per') in ('student', 'child') else 'shared' for r in row}
    if RECORD_NAME.search(pc['stem']) and who != {'student'}:
        return 'out', 'a record not given to each student'
    if c.grade <= 2 and pc['head'].get('piece') == 'story':
        return 'high', 'cards or read-aloud piece, K to 2'
    if len(SPANISH.findall(pc['body'])) > 12:
        return 'high', 'in two languages'
    if who != {'student'}:
        return 'high', 'shared' if 'shared' in who else 'who gets it is unclear'
    if not said and not told:
        return 'high', 'the day does not name it'
    if c.first.get(pc['path'], day) < day:
        return 'high', 'used on an earlier day'
    if other and day not in other:
        return 'high', 'marked for another day, but named today'
    if re.search(r'^Nothing else\b', pc['body'], re.M) or any(re.search(r'filled (?:in )?(?:after class|by the)', s) for s, _ in said):
        return 'high', 'its words are notes, or the teacher fills it in'
    if ROWS.search(pc['body'] + d['teacher']) or ASSIGNED.search(lists):
        return 'high', 'each student reads only a part'
    for t in [pc['title'] + ' ' + pc['stem'].replace('-', ' ')] + [s for s, _ in said]:
        if MAYBE.search(t):
            return 'high', 'a choice, route, repair or extra (%s)' % MAYBE.search(t)[0].lower()
    if ALOUD.search(pc['head'].get('teacher_note', '')) or re.search(r'\bread (?:this |it |each [\w ]+|all [\w ]+|every [\w ]+|[\w ]{0,20}twice )?aloud\b|\bread-aloud\b', pc['body'], re.I):
        return 'high', 'the piece says read aloud'
    if any(ALOUD.search(s) for s, _ in told + said):
        return 'high', 'the page says read aloud'
    day_part = re.sub(r'[^.\n]*\b(?:can read|may read|who asks|if needed)\b[^.\n]*', '', re.sub(r'^.*?### The day\n', '', prose, flags=re.S))
    parts = [b for b in re.split(r'^#### ', prose, flags=re.M)[1:] if '\u00ab%d\u00bb' % k in b]
    if any(READS.search(b) or BROAD.search(b) for b in parts) or not parts and (BROAD.search(prose) or BY_TEACHER.search(day_part) or READS.search(day_part)):
        return 'high', 'read aloud in the part that uses it'
    if any(re.search(r'\b(?:Re)?[Rr]ead (?:the |both |its |only |from )?(?:\w+ ){0,3}$', b) and not ALONE.search(s) for s, b in told):
        return 'high', 'the page may mean the teacher reads it'
    return 'low', 'one for each student, new today'


def page_parts(student):
    """The student page cut at each bold label: (label, text). The first part has no label."""
    out = [['', '']]
    for ln in student.splitlines():
        m = re.match(r'(?:\d+\.\s*)?\*\*(.+?)\*\*', ln)
        if m:
            out.append([m[1], ''])
        elif ln.startswith('### '):
            out.append(['', ''])
        out[-1][1] += ln + '\n'
    return out


def heard(c, d):
    """Words on the student page that the page says are read aloud, or used only if something fails (rule 6): (frame
    words, question words, words not every student is given)."""
    said = [s for s in re.split(r'(?<=[.?!])\s+|\n', d['teacher']) if ALOUD.search(s)]
    key = lambda t: {w for w in re.findall(r'[a-z]{3,}|\d+', t.lower())} - SMALL
    told = [key(s) for s in said]
    spoken = {r for s in said for r in REF.findall(s)}
    for b in re.split(r'^#### ', d['teacher'], flags=re.M)[1:]:
        if BROAD.search(b):                          # the teacher reads each question of this part
            spoken |= set(REF.findall(b)) or (set(REF.findall(d['student'])) if re.match(r'.*(?:own|check|assess|test)', b, re.I) else set())
    sides = [s for s in re.split(r'^(?=### )', d['student'], flags=re.M) if CUT.search(s)]
    cut = ''.join(sides)
    frame = asks = skip = 0
    for label, text in page_parts(d['student']):
        k = key(label)
        mine = words(text) + sum(words(stem(c.byid[r])) for r in REF.findall(text) if r in c.byid)
        if text.strip() and text.strip() in cut or ONLY_IF.search(text):
            skip += mine
        off = ONLY_IF.search(text) or text.strip() and text.strip() in cut or k and any(len(k & t) >= min(2, len(k)) for t in told) and len(k) < 9
        frame += words(text) if off else 0
        for r in REF.findall(text):
            if r in c.byid and (off or r in spoken or c.byid[r].get('path') == 'spoken' or
                                re.match(r'(?:Your|The) teacher reads', stem(c.byid[r]))):
                asks += words(stem(c.byid[r]))
    return frame, asks, skip


def count(c, d):
    """Both numbers for one day, and a line for each thing counted or left out."""
    h, day, seen, lines = d['head'], d['day'], set(), []
    page = words(d['student'])
    stems = sum(words(stem(c.byid[r])) for r in REF.findall(d['student']) if r in c.byid)
    every = d['teacher'] + '\n' + h.get('materials', '') + '\n' + h.get('print', '')
    all_print, all_asks = bool(ALL_PRINT.search(every)), bool(ALL_ASKS.search(every))
    if c.grade <= 2:                                 # the children's print is the teacher's to read if the page hints at it
        all_print = all_print or bool(ALOUD.search(every + d['student']) or BY_TEACHER.search(d['teacher']))
    off, offq, skip = heard(c, d)
    rows_each = bool(ROWS.search(d['teacher'] + d['student']) and not CUT.search(d['student']) or NO_PAGE.search(every))
    low = 0 if all_print or rows_each else page - off + (0 if all_asks else stems - offq)
    given = 0 if rows_each else page + stems - skip
    high = page + stems
    fresh(c.ask(d['student']), seen)
    lines.append(('page and questions', 'low' if low == high else 'part', page + stems,
                  'all print read aloud' if all_print else 'each student reads only some rows' if rows_each else
                  '%d in low, the rest read aloud or only if needed' % low if low != high else ''))
    ex = [i for i in c.items if i['check'] == 'exit' and i.get('day') == str(day) and (i.get('path') or '') in ('', 'paper')]
    said = all_print or all_asks or bool(ALOUD.search(d['exit']) or BY_TEACHER.search(d['exit'])) or c.grade <= 2
    xw = fresh('\n'.join(stem(i) for i in ex), seen)
    high += xw
    one = max([words(stem(i)) for i in ex], default=0) if len(ex) > 3 else xw      # many slips: one each, by need
    low += 0 if said else min(one, xw)
    given += min(one, xw)
    lines.append(('exit ticket', 'high' if said else 'low', xw, 'read aloud' if said else ''))
    pcs = [p for p in (piece(x) for x in leans(h)) if p]
    masked = (mask(h.get('materials', '') + '\n' + h.get('print', ''), pcs), mask(d['teacher'], pcs))
    got = [(verdict(c, d, pcs, k, masked), pc) for k, pc in enumerate(pcs)]
    sheets = texts = 0
    for (v, why), pc in sorted(got, key=lambda g: g[0][0] != 'low'):
        if v == 'out':
            lines.append((pc['path'], v, 0, why))
            continue
        if v == 'low' and (all_print or said and EXIT_NAME.match(pc['stem'])):
            v, why = 'high', 'all print read aloud' if all_print else 'the exit is read aloud'
        if why == 'reading passage':
            n = min(fresh(passage(pc['body']), seen), 120 * d['minutes'])
            texts += n
        else:
            mine, lead = todays(pc['body'], day)
            if pc['head'].get('piece') == 'check' and not REF.search(mine):
                mine += '\n' + '\n'.join(stem(i) for i in c.items if i['check'] == pc['head'].get('check') and
                                         i['stretch'] == pc['head'].get('stretch') and i.get('day') == str(day) and
                                         (i.get('path') or '') in ('', 'paper'))
            n = fresh(no_pictures(c.ask(mine)), seen)
            low += n if v == 'low' else 0
            given += n if v == 'low' or 'read aloud' in why or 'reads it' in why else 0
            n += fresh(no_pictures(c.ask(lead)), seen)
            sheets += n
        high += n
        lines.append((pc['path'], v, n, why))
    return dict(course=c.name, unit=d['path'].parent.name, day=day, cap=c.cap, page=page, stems=stems, exit=xw,
                sheets=sheets, texts=texts, low=low, given=given, high=high,
                over='surely' if low > c.cap else 'maybe' if high > c.cap else 'no',
                over_without_texts='yes' if high - texts > c.cap else 'no'), lines


# ------------------------------------------------------------------ the report
def group(c):
    return 'pilot' if c.name == 'math-4' else 'core' if c.subject in CORE else 'other'


def main(a):
    if '--self-test' in a:
        return self_test()
    opt = lambda k: a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else None
    if opt('--day'):
        course, unit, f = opt('--day').replace('.md', '').split('/')[-3:]
        c = Course(course)
        r, lines = count(c, next(d for d in c.days if d['path'].stem == f and d['path'].parent.name == unit))
        for nm, v, n, why in lines:
            print('  %-5s %5d  %s%s' % (v, n, nm, ' (%s)' % why if why else ''))
        print('low %d, in hand %d, high %d, cap %d: %s' % (r['low'], r['given'], r['high'], r['cap'],
                                                       {'no': 'not over'}.get(r['over'], r['over'] + ' over')))
        return 0
    todo = [opt('--course')] if opt('--course') else sorted(p.name for p in COURSES.iterdir() if p.is_dir())
    every, tot = [], defaultdict(lambda: [0] * 5)
    print('| Course | Days | Cap | Surely over | Maybe over | Maybe, passages left out | In hand over | Middle low | Middle high |')
    print('|---|---|---|---|---|---|---|---|---|')
    for name in todo:
        c = Course(name)
        res = [count(c, d)[0] for d in c.days]
        if not res:
            continue
        for r in res:
            r['group'] = group(c)
        every += res
        mid = lambda k: sorted(r[k] for r in res)[len(res) // 2]
        t = [len(res), sum(r['over'] == 'surely' for r in res), sum(r['over'] == 'maybe' for r in res),
             sum(r['over'] == 'maybe' and r['over_without_texts'] == 'yes' for r in res),
             sum(r['given'] > r['cap'] for r in res)]
        for g in (group(c), 'all'):
            tot[g] = [x + y for x, y in zip(tot[g], t)]
        print('| %s | %d | %d | %d | %d | %d | %d | %d | %d |' % (name, t[0], c.cap, *t[1:], mid('low'), mid('high')))
        if '--worst' in a or opt('--course'):
            for r in sorted(res, key=lambda r: (-(r['low'] > r['cap']), -r['low'] if r['low'] > r['cap'] else -r['high']))[:5]:
                print('    %s day %d: low %d, in hand %d, high %d (%s)' % (r['unit'], r['day'], r['low'], r['given'], r['high'],
                                                                            {'no': 'not over'}.get(r['over'], r['over'])))
    for g, t in tot.items():
        print('%s: %d days, %d surely over, %d maybe over (%d with passages left out), %d over in hand' % (g, *t))
    if opt('--csv'):
        with open(opt('--csv'), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, list(every[0]), lineterminator='\n')
            w.writeheader()
            w.writerows(every)
    return 0


def self_test():
    assert words('I can read ____ 12 words. {work} [[s01-P1-1]] <b>Yes</b> | no |') == 6
    seen = set()
    assert fresh('Name ___. Which one fits here best? Name ___. Which one fits here best?', seen) == 7
    assert fresh('Which one fits here best?', seen) == 0 and fresh('<img alt="a\nb" src="data:x\nyz ab">Cat', seen) == 1
    t = '# Cards\nRead one.\n## Day 4\nred\n## Day 5\nblue\n## Extra\ngreen'
    assert todays(t, 5)[0].strip() == '## Day 5\nblue' and 'Read one.' in todays(t, 5)[1]
    assert todays('## Days 4 to 6\nred', 5)[0] and not todays('## Days 4 and 6\nred', 5)[0]
    pcs = [dict(path='courses/x/u01-1/a-sheet.md', stem='a-sheet', title='Who could act?', head={}, body='')]
    s = list(near(mask('Copy Who could act? for each student.', pcs), 0))
    assert len(s) == 1 and owner(*s[0]) == 'student'
    s = list(near(mask('Per child: page. Per pair: a pen; Who could act?', pcs), 0))
    assert owner(*s[0]) == 'shared'
    assert ALL_PRINT.search('Read all print aloud at 18 point.') and not ALL_PRINT.search('Read all untaught words aloud.')
    assert ALL_ASKS.search('Ask each item once, aloud.') and BROAD.search('[[x]] Read each short prompt once.')
    assert not BROAD.search('Students read each card.') and CUT.search('Cut master: receive only your assigned strip.')
    try:                                         # lesson.py needs the markdown package; without it, skip the comparison
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import lesson
    except ImportError:
        print('reading_load: self-test ok (lesson.py not compared: the markdown package is missing)')
        return 0
    for p in sorted(COURSES.glob('*/u01-1/d001.md')):
        d, c = read_day(p), p.parent.parent.name
        assert words(d['student']) == lesson.words(d['student']), p
        assert cap_of(c) == lesson.defaults_cap(c), c
    print('reading_load: self-test ok')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
