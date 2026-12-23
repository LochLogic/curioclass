"""The blind answer-key read, and the one record of what each read found (Cory, 2026-11-29).

A report file is not a pass. A unit counts as read only when this script says so:

    python -X utf8 scripts/keyread.py draw <course> <unit> [--directions <file>]
                                                             the lead or runner, outside the sandbox, before the read
    python -X utf8 scripts/keyread.py pack <course> <unit> [--ids a,b | --changed] [--directions <file>]
                                                             start a read: a packet with no answers. The file holds
                                                             what the teacher says, reads or sets out, and no answers
    python -X utf8 scripts/keyread.py view <run> <file> --for a,b|none   one more card, sheet, picture or text, answers
                                                             left out; --for names the items that use it
    python -X utf8 scripts/keyread.py reveal <run>               the keys, only once answers.csv has every item
    python -X utf8 scripts/keyread.py close <run> --report <docs/reviews/...md> [--bad a,b] [--exposed a,b] [--unsolved a,b]
                                                             [--open "what is left"]
    python -X utf8 scripts/keyread.py record <course> <unit|plan-name> --kind key|plan --date D --result pass|fail|incomplete
                                             --cold yes|no|partial|unstated --report <path> [--open "..."]
    python -X utf8 scripts/keyread.py settle <course> <unit> --point "exact open point" --report <docs/reviews/...md>
                                                             the lead only: close one --open point that another job
                                                             or decision has settled; the report says how
    python -X utf8 scripts/keyread.py status [<course>]          every unit's state and why
    python -X utf8 scripts/keyread.py accept <course> <unit> --ids a,b --report <docs/reviews/...md> --reader "who"
                                             [--pages p1,p2:id1+id2] [--open "..."]
                                                             the owner only: count a blind read done outside this
                                                             tool (owner's call, DESK-ANSWERS 2026-12-01). Marks each
                                                             item at its present task, key and pages, as close does,
                                                             under a run named owner-accept-...; the report says how
                                                             the read was kept blind
    python -X utf8 scripts/keyread.py --self-test

draw fills _scratch/keyread-pictures/ with PNGs named by content hash and starts no read. pack and view copy these
pictures into the run. If a picture says "not drawn", the reader skips the browser and leaves the items that need
that picture unsolved. view names a JPG photo only when a page already shown in the run links to it.
pack writes _scratch/keyread/<run>/packet.md (item id, day, stem and the pictures, cards and texts the items print on)
and an empty answers.csv (item_id, answer, method). Columns come from an allow list, never "all but the answer".
Headers, comments, teacher sections and key lines are cut from every page, and a page that still holds an item's
full answer is withheld and named at reveal (it may be a key printed for children). reveal locks the answers (a
hash) and writes reveal.md. close refuses a changed answers file and works the result out itself:

- an item whose task (stem, figure, text, or a card it prints on) changed after pack was not solved cold as it now
  stands: it needs a new run by a new reader (pack --ids). A key that changed to agree with the answer is fine.
- an item that prints on a student page the reader was not shown was not solved as a student sees it, and needs one
  too. A day's student page prints an item by its id, [[like-this]].
- an item named in --unsolved was not solved (something a student has could not be shown), so it stays unread.
- an item named in --exposed (the reader saw its answer, by any route, before reveal) was not solved cold either.
  The script cannot see what else a reader opened, so every reader says so in the report, even when it is none.
- every other item, less --bad, is marked read in data/plans/<course>/item-reads.csv with a hash of its task, its key
  and each page and sheet it uses (pictures linked from them too). A change to another item's stem on the same
  page does not count against it; any other change to the page does.
- the unit passes when every exit, readiness, end and Exit box item is marked at its present text and nothing is
  open. An Exit box item is a judged exit item stored as practice (see is_check).

data/plans/reads.csv holds one row per unit per read, appended, never rewritten; the latest row of a unit counts.
`settle` adds a row too. It never changes an item's mark, never settles a bad, exposed or unsolved item, and the unit
still passes only when every item is marked at its present text and no other point is open.
`record` adds a row for a read done before this script (no item marks), or for a plan read. A unit with item marks
whose items change later reads "changed" until `pack --changed` is read: the unit is not passed while that is open.
plan_flow.py, section_run.py and the job runners ask passed() here; none of them looks for a report file.
"""
import argparse
import concurrent.futures
import csv
import datetime
import glob
import hashlib
import html
import io
import json
import os
import re
import struct
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import safe_write  # noqa: E402

ROOT = Path(os.environ['KEYREAD_ROOT']) if os.environ.get('KEYREAD_ROOT') else Path(__file__).resolve().parent.parent
CHECKS = ('exit', 'readiness', 'end')
EXIT_BOX = re.compile(r'[^-]+-(?:P\d+-)?[XE]\d')        # an exit item's id (social studies 3 uses E)
BOX_WORDS = re.compile(r'exit ?box', re.I)             # or the item's own words
SHOWN = ('item_id', 'day', 'check', 'stem', 'figure', 'path', 'text_id', 'text_ref')      # the allow list
TASK = ('stem', 'figure', 'path', 'text_id', 'text_ref')
KEY = ('answer', 'compute', 'value', 'steps', 'samples')
COLS = ['course', 'unit', 'kind', 'date', 'result', 'cold', 'report', 'run', 'open']
MARKS = ['item_id', 'task', 'key', 'run', 'date', 'pages']
NOTES = ('not settled: ', 'answer seen before reveal: ', 'not solved: ')      # close writes these; only a new read clears them
RESULTS, COLD = ('pass', 'fail', 'incomplete'), ('yes', 'no', 'partial', 'unstated')
KEYNAME = re.compile(r'key|answer|teacher|scor|feedback|administration|look-?for|rubric', re.I)
PHOTO = ('.jpg', '.jpeg')
KEYHEAD = re.compile(r'^keys?\b(?! cards?\b)|\banswer[- ]?keys?\b|\b(?:exit|item|assessment|readiness|practice|check|teacher)\s+(?:and\s+\w+\s+)?answers\b|^answers?\s*$|\bwith the answer in each\b|-answer$|\bwrong-answer letters\b|\bself-check\b|\bteacher|\bscor(?:e|es|ed|ing)\b|look-?for|\bkeys?\b(?=.*(only|private|exit|item))|\bprivate\b', re.I)
MARKED = re.compile(r'<!-- (reading|reserved)-text:start -->(.*?)<!-- (?:reading|reserved)-text:end -->', re.S)
CODE = re.compile(r'\[\[(?:\w+:)?([\w.-]+)\]\]')            # a page prints an item by its id
KNOWN = re.compile(r'text\b|reserved|reading notes|sources|origin|retired|.*teacher', re.I)   # a text file's ## headings
TEACHER = re.compile(r'[\s>*_]*teacher[ -]only\b', re.I)                                 # a paragraph that opens like this
KEYLINE = re.compile(r'^[\s>*|_-]*(?:(?:right|correct|expected|model|best)\s+)?(answers?|keys?|look[ -]?fors?|teachers?( note| only)?|scoring|samples?)\b[^:|]{0,20}[:|]', re.I)
# A key given mid-line after a card's ask, such as 'Say how many people saw it. Key: one, Lio.' (later.csv L189). A
# blank to fill ('Answer: ____') stays.
INLINEKEY = re.compile(r'(?<=[.?!)"\u201d*])\s+(?:\*\*)?(?:Keys?|Answers?|Look-?fors?)(?:\*\*)?\s*:(?:\*\*)?\s+(?![_\s.]*$).*$')
# On these card masters the quoted ask ends before the adult's answer. Stop at the end
# of this entry. Tables, artwork and a second labeled prompt on the line are separate material.
KEY_SENTENCE = r'[^\n.!?|<>\[\]*]+[.!?](?=\s|$)'
ASK_RIGHT = re.compile(r'((?:\*\*)?Ask:(?:\*\*)?[ \t]+["“][^"”\n]+["”])[ \t]+Right:[ \t]+'
                       + KEY_SENTENCE + r'(?:[ \t]+Wrong:[ \t]+' + KEY_SENTENCE
                       + r'|\n\n[^\n.!?|<>\[\]*]{1,200}\bis error [A-Z]{1,3}\.)')
SCORE_SENTENCE = re.compile(r'(?<=["”]) (?:Score [\w ,\-]+ separately, as present or not present'
                            r'|Accept either (?:position|choice) with (?:its|a) matching reason)\.')
STORY_GLOSS = re.compile(r'(?<=read aloud twice): the beginning \([^()\n<>\[\]]+\) and the ending \([^()\n<>\[\]]+\)$')
STUDENT_COPY = re.compile(r'^## Student (?:page|sheet|copy)\b[^\n]*\n.*?(?=^#{1,2} |\Z)', re.I | re.M | re.S)


def read_csv(p):
    if not Path(p).exists():
        return []
    with io.open(p, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def dump(cols, rows):
    s = io.StringIO()
    w = csv.DictWriter(s, cols, lineterminator='\n', extrasaction='ignore')
    w.writeheader()
    w.writerows(rows)
    return s.getvalue()


def sha(*parts):
    """A short hash. Line endings do not count: git changes them on checkout."""
    return hashlib.sha256('\x1f'.join(parts).replace('\r\n', '\n').encode('utf-8')).hexdigest()[:16]


def norm(s):
    return re.sub(r'\W+', ' ', html.unescape(s or '')).lower().strip()


def rel(p):
    return Path(p).resolve().relative_to(ROOT.resolve()).as_posix()


def plans(course):
    return ROOT / 'data' / 'plans' / course


def unit_name(u):
    u = str(u).strip()
    return u if not u.isdigit() else str(int(u))


def is_check(r):
    """An exit, readiness or end item, or an Exit box item: judged on paper at the exit, but stored as practice
    (check practice, judged teacher, no path, and an exit id or "Exit box" in its id, stem, steps or practice) so
    that lesson.py leaves it off the half slip."""
    return r.get('check') in CHECKS or (
        r.get('check') == 'practice' and r.get('judged') == 'teacher' and not (r.get('path') or '').strip()
        and bool(EXIT_BOX.match(r.get('item_id') or '')
                 or BOX_WORDS.search(' '.join(r.get(k) or '' for k in ('item_id', 'stem', 'steps', 'practice')))))


def unit_items(course, unit):
    """The unit's check items, and any course check item (stretch C) given on one of the unit's days."""
    unit = unit_name(unit)
    days = {r['day'] for r in read_csv(plans(course) / 'days.csv') if (r.get('unit') or '').split('.')[0] == unit}
    return [r for r in read_csv(plans(course) / 'items.csv') if is_check(r)
            and (r.get('stretch') == unit or (r.get('stretch') == 'C' and r.get('day') in days))]


def text_paths(course, r):
    """The text files an item names (one id, or several with spaces between)."""
    ps = [ROOT / 'courses' / course / 'texts' / (t + '.md') for t in (r.get('text_id') or '').split()]
    return [p for p in ps if p.exists()]


def task_hash(course, r):
    return sha(*[r.get(k) or '' for k in TASK], *([blind(t) for t in text_paths(course, r)] or ['']))


def key_hash(r):
    return sha(*[r.get(k) or '' for k in KEY])


# ---------------------------------------------------------------- pages with the answers left out

def page_body(p):
    """The part of a page a student sees: no header, comment, teacher section or key line."""
    t = Path(p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
    t = re.sub(r'\A﻿?---\n.*?\n---\n', '', t, flags=re.S)
    if Path(p).parent.name == 'texts' and MARKED.search(t):
        # only the marked student text, whole; a reserved passage is student text too, given with its own check item
        t = '\n\n'.join(m.group(2).strip() for m in MARKED.finditer(t))
        return re.sub(r'<!--.*?-->', '', t, flags=re.S).strip() + '\n'
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    want = None
    if re.fullmatch(r'd\d+\.md', Path(p).name):
        want = 'student page'
    elif Path(p).parent.name == 'texts':
        want = ('text', 'reserved')
    out, skip, inside, note = [], 0, want is None, False
    for ln in t.split('\n'):
        note = bool(ln.strip()) and not ln.startswith('#') and (note or bool(TEACHER.match(ln)))
        h = re.match(r'(#{1,6})\s+(.*)', ln)
        if h:
            n, title = len(h.group(1)), h.group(2).strip()
            if want and n == 2:
                inside = title.lower().startswith(want)
            if skip and n <= skip:
                skip = 0
            if not skip and KEYHEAD.search(title):
                skip = n
        if inside and not skip and not note and not KEYLINE.match(ln):
            out.append(INLINEKEY.sub('', ln))
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip() + '\n'


def card_text(text):
    return SCORE_SENTENCE.sub('', ASK_RIGHT.sub(r'\1', text or ''))


def teacher_record(p, head):
    if not re.search(r'(?:^|-)(?:log|record)(?:-|$)', Path(p).stem):
        return False
    if Path(p).stem in ('record', 'record-continuation') and all('**%d**' % mark in head for mark in (2, 1, 0)):
        if re.search(r'^\|[^\n]*(?:Component marks|Item marks|Dated evidence and support used) \|', head, re.M):
            return True
    return bool(re.search(r'^(?:Use pupil codes and keep this log restricted\.|Kept in the teacher folder\b.*Roster numbers\b|'
                          r'A teacher sheet with one row for each pair\b|The teacher keeps one record for each group\b)', head, re.M))


def student_copy(p, body):
    if Path(p).parent.name == 'texts':
        return body
    if teacher_record(p, body[:1500]) and STUDENT_COPY.search(body):
        body = '\n'.join(STUDENT_COPY.findall(body))
    return card_text(body)


def blind(p):
    return student_copy(p, page_body(p))


def item_fields(course, row):
    """Keep source locations and reading directions. Omit a synopsis only with the reading available."""
    for field in SHOWN[1:]:
        value = (row.get(field) or '').strip()
        if field == 'stem':
            value = card_text(value)
        elif field == 'text_ref' and STORY_GLOSS.search(value):
            texts = text_paths(course, row)
            if texts and len(texts) == len(row['text_id'].split()) and all(not refusal(p) and not no_text(p) for p in texts):
                value = STORY_GLOSS.sub('', value)
        if value:
            yield field, value


def links(p, text=None):
    """The picture files a page shows by link, in order."""
    out = []
    if Path(p).suffix == '.md':
        for m in re.finditer(r'!\[[^\]]*\]\(<?([^)>"]+?)>?(?:\s+"[^"]*")?\)|\bsrc="([^"]+)"',
                             blind(p) if text is None else text):
            t = unquote(m.group(1) or m.group(2))
            f = Path(p).parent / t
            if not re.match(r'[a-z]+:', t) and f not in out:
                out.append(f)
    return out


def page_hash(p, r, every):
    """What item r's student sees on a page: its text and linked pictures, less the stems of the other items."""
    if not Path(p).exists():
        return 'missing'
    flat = lambda s: ' '.join(html.unescape(s or '').split())  # noqa: E731
    if Path(p).suffix != '.md':
        return file_hash(p)
    t, own = flat(blind(p)), flat(card_text(r['stem']))
    for s in sorted({flat(card_text(x['stem'])) for x in every if x['item_id'] != r['item_id']}, key=lambda s: (-len(s), s)):
        if len(s.split()) >= 4 and s not in own and own not in s:
            t = t.replace(s, '')
    return sha(flat(t), *[file_hash(f) for f in links(p)])


def file_hash(f):
    if not Path(f).exists():
        return 'missing'
    b = Path(f).read_bytes()
    return hashlib.sha256(b.replace(b'\r\n', b'\n') if Path(f).suffix != '.png' else b).hexdigest()[:16]


ITEM_MARK = re.compile(r'<!--\s*item:\s*([\w.-]+)\s*-->')
BLOCK_END = re.compile(r'<!--\s*item:|^#{1,6} ', re.M)


def item_block(text, item_id):
    """Item item_id's own block in a page's raw text: from each of its <!-- item: id --> marks to the next item mark or
    heading, comments dropped, flattened. '' when the page carries no mark for it (the page is then all context)."""
    text = (text or '').replace('\r\n', '\n')
    out = []
    for m in ITEM_MARK.finditer(text):
        if m.group(1) != item_id:
            continue
        rest = text[m.end():]
        e = BLOCK_END.search(rest)
        out.append(re.sub(r'<!--.*?-->', '', rest[:e.start()] if e else rest, flags=re.S))
    return ' '.join(' '.join(html.unescape(card_text(b)).split()) for b in out)


def block_hash(p, r):
    """The item's own block, and the pictures the page links (a picture is checked by looking, not by a delta read)."""
    if Path(p).suffix != '.md' or not Path(p).exists():
        return sha('')
    t = Path(p).read_text(encoding='utf-8', errors='replace')
    return sha(item_block(t, r['item_id']), *[file_hash(f) for f in links(p)])


def mark_hash(p, r, every):
    """What a read of item r on page p rests on (2026-12-08, per-item stamps): b<its own block>.<the whole page>. A change
    to the block sends the item back to a reader; a change only around it waits for a delta read of the page."""
    if Path(p).suffix != '.md':
        return page_hash(p, r, every)                  # a picture or other file: any change sends the item back
    return 'b%s.%s' % (block_hash(p, r), page_hash(p, r, every))


def mark_state(p, r, every, saved):
    """'same'; 'context' (only the page around the item changed); or 'item' (its own block changed, or an old
    whole-page mark no longer matches)."""
    if saved.startswith('b') and '.' in saved:
        b, _, pg = saved[1:].partition('.')
        if not Path(p).exists() or b != block_hash(p, r):
            return 'item'
        return 'same' if pg == page_hash(p, r, every) else 'context'
    return 'same' if saved == page_hash(p, r, every) else 'item'


def no_text(p):
    """True for a reading text with no student text that can be told apart from its teacher notes, or with unmarked
    sections under headings this script does not know, which it would leave out."""
    if Path(p).parent.name != 'texts':
        return False
    raw = Path(p).read_text(encoding='utf-8', errors='replace')
    odd = [h for h in re.findall(r'(?m)^## +(.*)', raw) if not KNOWN.match(h)]
    return bool(odd and not MARKED.search(raw)) or not re.sub(r'(?m)^#.*$', '', blind(p)).strip()


def refusal(p):
    """Why a page cannot be shown before the answers are locked, or None."""
    p = Path(p).resolve()
    if not p.exists():
        return 'no such file'
    parts = p.relative_to(ROOT.resolve()).parts if ROOT.resolve() in p.parents else ()
    if len(parts) < 4 or parts[0] != 'courses' or p.suffix not in ('.md', '.svg', '.csv', '.txt'):
        return 'only a card, student page or text under courses/<course>/ can be shown'
    if KEYNAME.search(p.stem):
        return 'its name says it is a key or a teacher page'
    if p.suffix == '.md' and parts[2] != 'texts':
        raw = p.read_text(encoding='utf-8', errors='replace')
        head = raw[:1500]
        if re.search(r'^audience:\s*teacher', head, re.M) or re.search(r'^piece:\s*(record|opener|family)\s*$', head, re.M):
            return 'it is a teacher or family page'
        if teacher_record(p, head) and not STUDENT_COPY.search(raw):
            return 'it is a teacher record'
    return None


def prints(text, items, keep=None):
    """The items whose full answer the text holds. Only answers long enough not to match by chance."""
    body = ' %s ' % norm(text)
    return [r['item_id'] for r in items
            if len(norm(r.get('answer')).split()) >= 5 and ' %s ' % norm(r['answer']) in body]


def unit_dir(unit):
    return 'u%02d-*' % int(unit) if unit.isdigit() else 'u*'


CHROME = next((c for c in (os.environ.get('KEYREAD_CHROME', ''), r'C:\Program Files\Google\Chrome\Application\chrome.exe',
                           '/opt/pw-browsers/chromium') if c and os.path.exists(c)),
              r'C:\Program Files\Google\Chrome\Application\chrome.exe')   # cloud sessions: Playwright's Chromium (2026-12-08)
NOTEXT = ('keyread cannot tell its student text from its teacher notes (put the student text between '
          'reading-text:start and reading-text:end comments first)')
LONG = re.compile(r'(\sd=")([^"]{400,})(")')


def picture_cache():
    return ROOT / '_scratch' / 'keyread-pictures'


def png_bytes(path):
    """Read a PNG only if its chunks and compressed image data are whole."""
    try:
        data = path.read_bytes()
    except OSError:
        return b''
    if not data.startswith(b'\x89PNG\r\n\x1a\n'):
        return b''
    pos, header, palette, pixels = 8, None, False, []
    while pos + 12 <= len(data):
        size, kind = struct.unpack_from('>I4s', data, pos)
        end = pos + 8 + size
        if end + 4 > len(data) or zlib.crc32(data[pos + 4:end]) != struct.unpack_from('>I', data, end)[0]:
            return b''
        if pos == 8:
            if kind != b'IHDR' or size != 13:
                return b''
            header = struct.unpack_from('>2I5B', data, pos + 8)
        elif kind == b'IHDR':
            return b''
        elif kind == b'PLTE':
            palette = 0 < size <= 768 and size % 3 == 0 and not pixels
        elif kind == b'IDAT':
            pixels.append(data[pos + 8:end])
        elif kind == b'IEND' and not size and end + 4 == len(data) and pixels:
            width, height, depth, color, compress, filter_method, interlace = header
            channels, depths = {0: (1, (1, 2, 4, 8, 16)), 2: (3, (8, 16)), 3: (1, (1, 2, 4, 8)),
                                4: (2, (8, 16)), 6: (4, (8, 16))}.get(color, (0, ()))
            if (not width or not height or depth not in depths or (color == 3 and not palette)
                    or compress or filter_method or interlace not in (0, 1)):
                return b''
            passes = ([(0, 0, 8, 8), (4, 0, 8, 8), (0, 4, 4, 8), (2, 0, 4, 4), (0, 2, 2, 4),
                       (1, 0, 2, 2), (0, 1, 1, 2)] if interlace else [(0, 0, 1, 1)])
            rows = [(((width - x + dx - 1) // dx * channels * depth + 7) // 8 + 1, (height - y + dy - 1) // dy)
                    for x, y, dx, dy in passes if x < width and y < height]
            expected = sum(stride * count for stride, count in rows)
            try:
                stream = zlib.decompressobj()
                raw = stream.decompress(b''.join(pixels), expected + 1)
            except (zlib.error, OverflowError):
                return b''
            if not stream.eof or stream.unused_data or len(raw) != expected:
                return b''
            start = 0
            for stride, count in rows:
                stop = start + stride * count
                if any(n > 4 for n in raw[start:stop:stride]):
                    return b''
                start = stop
            return data
        pos = end + 4
    return b''


def screenshot(page, png):
    if os.path.exists(CHROME):
        try:
            subprocess.run([CHROME, '--headless=new'] + ([] if os.name == 'nt' else ['--no-sandbox']) + ['--disable-extensions', '--log-level=3', '--disable-gpu', '--hide-scrollbars', '--no-first-run',
                            '--user-data-dir=' + str(png.parent / 'profile'), '--window-size=1000,1000',
                            '--screenshot=' + str(png), page.as_uri()], timeout=60,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except (OSError, subprocess.TimeoutExpired):
            pass


def put_png(png, data):
    """Save a whole PNG under its name. The new file is made in its own folder, so it gets that folder's permissions.
    A file moved out of a temporary directory keeps that directory's private ones (Python 3.13 on Windows), and a
    sandboxed reader cannot open it."""
    temp = png.with_name('.%s-%d.tmp' % (png.stem, os.getpid()))
    try:
        temp.write_bytes(data)
        temp.replace(png)
    finally:
        temp.unlink(missing_ok=True)


def render_png(svg, png, page=None):
    """Publish the screenshot only after Chrome writes a whole PNG."""
    with tempfile.TemporaryDirectory(dir=png.parent.parent, ignore_cleanup_errors=True) as tmp:
        temp = Path(tmp) / png.name
        page = page if page is not None else temp.with_suffix('.html')
        page.write_text('<!doctype html><meta charset="utf-8"><style>body{margin:8px;background:#fff}svg{width:980px'
                        '!important;height:auto!important;max-height:980px!important}</style>' + svg, encoding='utf-8')
        screenshot(page, temp)
        data = png_bytes(temp)
    if not data:
        return False
    put_png(png, data)
    return True


def draw(svg, d):
    """Use the cached picture when it is whole, or try drawing it as before."""
    pd = d / 'pictures'
    pd.mkdir(exist_ok=True)
    png = pd / (sha(svg) + '.png')
    page = png.with_suffix('.html')
    if not png_bytes(png):
        cached = png_bytes(picture_cache() / png.name)
        if cached:
            put_png(png, cached)
        elif not render_png(svg, png, page):
            return 'not drawn; open ' + rel(page)
    return rel(png)


def view_page(p, course, every):
    """The text view can show, or the reason or answers that keep it out."""
    why = refusal(p)
    if why:
        return '', why, []
    if p.suffix == '.md' and no_text(p):
        return '', NOTEXT, []
    parts = rel(p).split('/')
    if parts[1] != course:
        return '', 'another course', []
    body = page_body(p) if p.suffix == '.md' else p.read_text(encoding='utf-8', errors='replace')
    if parts[2] == 'texts':
        return body, None, []
    text = student_copy(p, body) if p.suffix == '.md' else body
    # A page already withheld for printing a full answer still needs review after reveal.
    leak = prints(body, every) or (prints(text, every) if text != body else [])
    said = choices(p)
    return text, None, [i for i in leak if i not in said]


CHOICES = re.compile(r'<!--\s*keyread:\s*choices\s+([^>]*?)-->')


def choices(p):
    """Items whose answer the page prints as one of the lines a child chooses among (declared on the page by the
    lead, and listed at reveal so the reader checks that nothing on the page marks it as the answer)."""
    if p.suffix != '.md' or not p.exists():
        return set()
    return {i for m in CHOICES.findall(p.read_text(encoding='utf-8', errors='replace'))
            for i in re.split(r'[\s,]+', m.strip()) if i}


def photo_refusal(p, st, every):
    """Why a photo cannot be shown, or None. Only one linked from a page this run already showed can be."""
    real = p.resolve()
    parts = real.relative_to(ROOT.resolve()).parts if ROOT.resolve() in real.parents else ()
    if not p.exists():
        return 'no such file'
    if len(parts) < 4 or parts[:2] != ('courses', st['course']):
        return 'another course'
    if KEYNAME.search(p.stem):
        return 'its name says it is a key or a teacher page'
    for name in sorted(set(st['pages']) | set(st['viewed'])):
        page = ROOT / name
        if page.suffix == '.md' and page.exists():
            why, leak = view_page(page, st['course'], every)[1:]
            if not why and not leak and any(f.resolve() == real for f in links(page)):
                return None
    return 'no page shown in this run links to this photo'


def svg_file(text):
    return re.sub(r'\A.*?(?=<svg\b)', '', text, flags=re.S)


def pictures(text, render, course, every, p=None):
    """Name the pictures in the student text and shorten long map outlines."""
    def one(m):
        svg = m.group(0)
        return '[Picture, look at it: %s]\n%s' % (render(svg), LONG.sub(r'\1(outline, see the picture)\3', svg))
    if p and p.suffix == '.svg':
        return '%s\n[Picture, look at it: %s]' % (LONG.sub(r'\1(outline, see the picture)\3', text),
                                                 render(svg_file(text)))
    linked = links(p, text) if p else []
    text = re.sub(r'<svg\b.*?</svg>', one, text, flags=re.S)
    for f in linked:
        if not f.exists():
            text += '\n[Linked picture %s is missing: say so]\n' % f.name
        elif f.suffix == '.svg':
            svg, why, leak = view_page(f, course, every)
            if not why and not leak:
                text += '\n[Linked picture %s, look at it: %s]\n' % (f.name, render(svg_file(svg)))
        elif ROOT.resolve() in f.resolve().parents:
            text += '\n[Linked picture, look at it: %s]\n' % rel(f)
    return text


def pages(course, unit, items):
    """{path: [item ids printed on it]} for the unit's own pages."""
    out = {}
    stems = [(r['item_id'], norm(r['stem']), norm(card_text(r['stem']))) for r in items]
    for f in sorted(glob.glob(str(ROOT / 'courses' / course / unit_dir(unit) / '*.md'))):
        p = Path(f)
        raw = p.read_text(encoding='utf-8', errors='replace')
        marks = set(re.findall(r'item:\s*([\w.-]+)', raw))
        body = norm(raw)
        marks |= set(CODE.findall(blind(p)))
        ids = [i for i, original, student in stems if i in marks or
               any(len(s.split()) >= 4 and s in body for s in (original, student))]
        if ids:
            out[p] = ids
    return out


def student_pages(course, unit, items):
    """({page: ids} a reader is shown, {page: the items whose answer it prints} held back until reveal)."""
    shown, withheld = {}, {}
    every = unit_items(course, unit)
    for p, on in pages(course, unit, items).items():
        text, why, leak = view_page(p, course, every)
        if why:
            continue
        if not set(CODE.findall(text)) & set(on) and '<!-- item' not in p.read_text(
                encoding='utf-8', errors='replace') and not any(
                norm(card_text(r['stem'])) in norm(text) for r in items if r['item_id'] in on):
            continue                                   # the stem is only on the page's teacher side
        if leak:
            withheld[rel(p)] = leak
        else:
            shown[rel(p)] = on
    return shown, withheld


# ---------------------------------------------------------------- a run

def run_dir(run):
    d = ROOT / '_scratch' / 'keyread' / run
    if not (d / 'run.json').exists():
        sys.exit('keyread: no run %r (see _scratch/keyread/)' % run)
    return d


def state(run):
    return json.loads((run_dir(run) / 'run.json').read_text(encoding='utf-8'))


def save(st):
    d = ROOT / '_scratch' / 'keyread' / st['run']
    (d / 'run.json').write_text(json.dumps(st, indent=1), encoding='utf-8')


def chosen(st):
    ids = set(st['items'])
    return [r for r in read_csv(plans(st['course']) / 'items.csv') if r['item_id'] in ids]


def directions_text(directions, every, course=''):
    """The directions and the items whose answer they print. A choice item whose directions read its options aloud
    holds its answer among them: that is no leak when a wrong option (wrongs.csv `shown`) is read out too (SEL K-2
    s01-E6, 2026-12-15)."""
    said = Path(directions).read_text(encoding='utf-8').strip() if directions else ''
    leak = prints(said, every) if said else []
    if leak and course:
        body = ' %s ' % norm(said)
        shown = {}
        for w in read_csv(plans(course) / 'wrongs.csv'):
            if norm(w.get('shown')):
                shown.setdefault(w['item_id'], []).append(norm(w['shown']))
        leak = [i for i in leak if not any(' %s ' % x in body for x in shown.get(i, []))]
    return said, leak


def draw_unit(course, unit, directions=''):
    """Fill the picture cache with what a blind read can show."""
    cache = picture_cache()
    seen = set()
    made = already = failed = 0

    def cache_picture(svg):
        nonlocal made, already, failed
        name = sha(svg) + '.png'
        if name not in seen:
            seen.add(name)
            png = cache / name
            try:
                if png_bytes(png):
                    already += 1
                elif render_png(svg, png):
                    made += 1
                else:
                    failed += 1
            except OSError:
                failed += 1
        return name

    try:
        unit = unit_name(unit)
        every = unit_items(course, unit)
        said, leak = directions_text(directions, every, course)
        if leak:
            failed += 1
        else:
            cache.mkdir(parents=True, exist_ok=True)
            if said:
                pictures(said, cache_picture, course, every, Path(directions))
            for r in every:
                for _, value in item_fields(course, r):
                    pictures(value, cache_picture, course, every)
            # The packet pages are among these. Also cover pages view can show without a printed item.
            home = ROOT / 'courses' / course
            paths = {p for d in home.glob(unit_dir(unit)) if d.is_dir() for p in d.rglob('*') if p.is_file()}
            paths.update(t for r in every for t in text_paths(course, r))
            for p in sorted(paths):
                text, why, leak = view_page(p, course, every)
                if not why and not leak:
                    pictures(text, cache_picture, course, every, p)
    except (OSError, UnicodeError):
        failed += 1
    print('made %d, already there %d, failed %d' % (made, already, failed))
    return int(bool(failed))


def pack(course, unit, ids=None, changed=False, directions=''):
    unit = unit_name(unit)
    every = unit_items(course, unit)
    if not every:
        sys.exit('keyread: %s unit %s has no exit, readiness or end items' % (course, unit))
    items = every
    if changed:
        items = [r for r in every if r['item_id'] in set(unread(course, unit))]
    if ids:
        missing = set(ids) - {r['item_id'] for r in every}
        if missing:
            sys.exit('keyread: not check items of this unit: ' + ', '.join(sorted(missing)))
        items = [r for r in every if r['item_id'] in set(ids)]
    if not items:
        sys.exit('keyread: every item of this unit is already marked read as it now stands')
    bare = sorted({rel(t) for r in items for t in text_paths(course, r) if no_text(t)})
    if bare:
        sys.exit('keyread: not packed, %s: %s' % (NOTEXT, ', '.join(bare)))
    said, leak = directions_text(directions, every, course)
    if leak:
        sys.exit('keyread: not packed, the directions print the answer of: ' + ', '.join(leak))
    stamp = datetime.datetime.now()
    n, tag = 1, 'u%02d' % int(unit) if unit.isdigit() else 'u' + unit.lower()
    while True:
        run = '%s-%s-%s-%d' % (course, tag, stamp.strftime('%Y%m%d'), n)
        d = ROOT / '_scratch' / 'keyread' / run
        try:
            d.mkdir(parents=True)
            break
        except FileExistsError:
            n += 1

    def render(svg):
        return draw(svg, d)

    shown, withheld = student_pages(course, unit, items)
    texts = sorted({rel(t) for r in items for t in text_paths(course, r)})
    out = ['# Blind packet: %s unit %s, %d items (run %s)\n' % (course, unit, len(items), run),
           'Solve every item from this packet. Write your answer and method for each id in answers.csv beside this '
           'file. On a page, [[an item id]] is where that item prints. Open no items.csv, plan, day, key or report first. If an item needs another card or page, use '
           '`python -X utf8 scripts/keyread.py view %s <file> --for <its item ids, or none>`. '
           'A source sheet or picture an item needs must be viewed with --for, so a later change to it is noticed. If it cannot be solved from what a student is given, '
           'write that as its answer and say what is missing.\n' % run, '## Items\n']
    for r in items:
        out.append('### %s\n' % r['item_id'])
        for k, value in item_fields(course, r):
            out.append('- %s: %s' % (k, pictures(value, render, course, every)))
        on = [p for p, i in shown.items() if r['item_id'] in i]
        if on:
            out.append('- printed on: ' + ', '.join(on))
        out.append('')
    if said:
        out.append('## What the teacher says, reads or sets out\n\n%s\n' %
                   pictures(said, render, course, every, Path(directions)))
    out.append('## Pages the items print on\n')
    for p in shown:
        out.append('### Page %s\n\n%s' % (p, pictures(blind(ROOT / p), render, course, every, ROOT / p)))
    out.append('## Other pages of the unit you can ask for with `view`\n')
    for f in sorted(glob.glob(str(ROOT / 'courses' / course / unit_dir(unit) / '*'))):
        if os.path.isfile(f) and rel(f) not in shown and rel(f) not in withheld and not refusal(f):
            out.append('- ' + rel(f))
    out.append('\n## Texts (ask for one with `view`)\n')
    out += ['- ' + t for t in texts] or ['(none)']
    (d / 'packet.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    (d / 'answers.csv').write_text(dump(['item_id', 'answer', 'method'], [{'item_id': r['item_id']} for r in items]),
                                   encoding='utf-8')
    st = dict(run=run, course=course, unit=unit, date=stamp.strftime('%Y-%m-%d'), items=[r['item_id'] for r in items],
              task={r['item_id']: task_hash(course, r) for r in items},
              pages={p: {r['item_id']: mark_hash(ROOT / p, r, every) for r in items if r['item_id'] in i}
                     for p, i in shown.items()},
              withheld=withheld, viewed=[], directions=said)
    save(st)
    print('run %s: %d items, %d pages shown, %d pages held back\npacket %s\nanswers %s' % (
        run, len(items), len(shown), len(withheld), rel(d / 'packet.md'), rel(d / 'answers.csv')))
    return run


def view(run, path, used=()):
    st, p = state(run), ROOT / path
    if set(used) - set(st['items']):
        sys.exit('keyread: --for names items not in this run: ' + ', '.join(sorted(set(used) - set(st['items']))))
    if used and st.get('locked'):
        sys.exit('keyread: the answers are locked, so no page can be tied to an item now; use --for none')
    every = unit_items(st['course'], st['unit'])
    photo = p.suffix.lower() in PHOTO
    text, why, leak = ('', photo_refusal(p, st, every), []) if photo else view_page(p, st['course'], every)
    if why:
        sys.exit('keyread: not shown: ' + why)
    if leak:
        st['withheld'][rel(p)] = leak
        save(st)
        sys.exit('keyread: not shown until reveal: the page may print an answer')
    if rel(p) not in st['viewed']:
        st['viewed'].append(rel(p))
    if rel(p).split('/')[2] != 'texts':                # a text counts through its item's text_id
        for r in chosen(st):
            if r['item_id'] in used:
                h = mark_hash(p, r, every)
                if st['pages'].setdefault(rel(p), {}).setdefault(r['item_id'], h) != h:
                    sys.exit('keyread: that page changed since you first saw it; start a new run')
    save(st)
    if photo:
        print('[Picture, look at it: %s]' % rel(p))
        return
    d = run_dir(run)
    print(pictures(text, lambda svg: draw(svg, d), st['course'], every, p))


def answers(st):
    d = run_dir(st['run'])
    raw = (d / 'answers.csv').read_bytes()
    rows = read_csv(d / 'answers.csv')
    got = [r.get('item_id') for r in rows]
    blank = [r.get('item_id') or '?' for r in rows if not (r.get('answer') or '').strip() or not (r.get('method') or '').strip()]
    if sorted(map(str, got)) != sorted(st['items']):
        sys.exit('keyread: answers.csv must hold each packet item once: missing %s, extra or twice %s' % (
            sorted(set(st['items']) - set(got)) or 'none',
            sorted({str(x) for x in got if x not in st['items'] or got.count(x) > 1}) or 'none'))
    if blank:
        sys.exit('keyread: no answer or method for ' + ', '.join(blank))
    return hashlib.sha256(raw).hexdigest()


def reveal(run):
    st = state(run)
    lock = answers(st)
    if st.get('locked') and st['locked'] != lock:
        sys.exit('keyread: answers.csv changed after it was locked; put it back as it was')
    items = chosen(st)
    moved = [r['item_id'] for r in items if task_hash(st['course'], r) != st['task'][r['item_id']]]
    if not st.get('locked') and (moved or len(items) != len(st['items'])):
        sys.exit('keyread: the data changed after pack (%s); start a new run' % (', '.join(moved) or 'an item is gone'))
    d = run_dir(run)
    if not st.get('locked'):
        st['locked'] = lock
        save(st)
    days = {r['day']: r for r in read_csv(plans(st['course']) / 'days.csv')}
    wrongs = read_csv(plans(st['course']) / 'wrongs.csv')
    mine = {r['item_id']: r for r in read_csv(d / 'answers.csv')}
    out = ['# Keys: run %s (answers locked)\n' % run]
    for r in items:
        g = days.get(r.get('day') or '', {})
        out.append('## %s\n' % r['item_id'])
        out.append('- YOUR ANSWER: %s\n- YOUR METHOD: %s' % (mine[r['item_id']]['answer'], mine[r['item_id']]['method']))
        out.append('- day goal: %s (%s)' % (g.get('goal', ''), g.get('codes', '')))
        out += ['- %s: %s' % (k, v) for k, v in r.items() if k not in ('item_id', 'version') and (v or '').strip()]
        out += ['- wrong answer %s: %s (%s)' % (w.get('error', ''), w.get('shown') or w.get('value', ''), w.get('note', ''))
                for w in wrongs if w.get('item_id') == r['item_id']]
        out.append('')
    out.append('## Pages held back because they print an answer (check each: would a student hold it?)\n')
    out += ['- %s: %s' % (p, ', '.join(i)) for p, i in st['withheld'].items()] or ['(none)']
    said = {}
    for name in sorted(set(st['pages']) | set(st['viewed'])):
        ids = choices(ROOT / name) & set(st['items'])
        if ids:
            said[name] = sorted(ids)
    out.append('\n## Pages shown though they print an answer as a choice (check each: does anything on it mark the answer?)\n')
    out += ['- %s: %s' % (p, ', '.join(i)) for p, i in said.items()] or ['(none)']
    (d / 'reveal.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('answers locked; keys in ' + rel(d / 'reveal.md'))


def append(path, cols, rows):
    with safe_write.lock(path):
        old = read_csv(path)
        safe_write.replace(path, dump(cols, old + rows))


def close(run, report, bad=(), still='', exposed=(), unsolved=()):
    st = state(run)
    if not st.get('locked'):
        sys.exit('keyread: reveal first')
    if st.get('closed'):
        sys.exit('keyread: this run is already closed; a new look needs a new run')
    if answers(st) != st['locked']:
        sys.exit('keyread: answers.csv changed after it was locked')
    if not (ROOT / report).is_file() or not report.replace('\\', '/').startswith('docs/reviews/'):
        sys.exit('keyread: no report at %s (it belongs in docs/reviews/<course>/)' % report)
    unknown = (set(bad) | set(exposed) | set(unsolved)) - set(st['items'])
    if unknown:
        sys.exit('keyread: --bad, --exposed or --unsolved names items not in this run: ' + ', '.join(sorted(unknown)))
    if any(r['report'] == report.replace('\\', '/') and r['run'] != run for r in records()):
        sys.exit('keyread: that report belongs to an earlier read; write a new one')
    course, unit = st['course'], st['unit']
    now = {r['item_id']: r for r in chosen(st)}
    redo = {i for i in st['items'] if i not in now or task_hash(course, now[i]) != st['task'][i]}
    every = unit_items(course, unit)
    for p, v in st['pages'].items():
        redo |= {i for i, h in v.items() if i not in now or mark_state(ROOT / p, now[i], every, h) == 'item'}
    for p, on in student_pages(course, unit, list(now.values()))[0].items():
        redo |= {i for i in on if i not in st['pages'].get(p, {})}         # a page this reader was not shown
    redo |= set(exposed) | set(unsolved)
    ok = [i for i in st['items'] if i not in redo and i not in bad]
    today = datetime.date.today().isoformat()
    path = plans(course) / 'item-reads.csv'
    with safe_write.lock(path):
        old = {r['item_id']: r for r in read_csv(path)}
        for i in st['items']:
            old.pop(i, None)
        for i in ok:
            old[i] = dict(item_id=i, task=task_hash(course, now[i]), key=key_hash(now[i]), run=run, date=today,
                          pages='; '.join('%s=%s' % (p, v[i]) for p, v in sorted(st['pages'].items()) if i in v))
        safe_write.replace(path, dump(MARKS, [old[i] for i in sorted(old)]))
    left = unread(course, unit)
    result = 'pass' if not left and not still.strip() and not bad else 'fail' if bad else 'incomplete'
    note = [still.strip()] if still.strip() else []
    if bad:
        note.append(NOTES[0] + ', '.join(sorted(bad)))
    if exposed:
        note.append(NOTES[1] + ', '.join(sorted(exposed)))
    if unsolved:
        note.append(NOTES[2] + ', '.join(sorted(unsolved)))
    cold = 'yes' if not exposed else 'no' if set(exposed) == set(st['items']) else 'partial'
    append(ROOT / 'data' / 'plans' / 'reads.csv', COLS, [dict(
        course=course, unit=unit, kind='key', date=today, result=result, cold=cold,
        report=report.replace('\\', '/'), run=run, open='; '.join(note))])
    st['closed'] = today
    save(st)
    print('%s unit %s: %s (%d of %d items in this run marked read)' % (course, unit, result, len(ok), len(st['items'])))
    if redo:
        print('changed since the packet, printed on a page not shown, seen before reveal or not solved, so a new reader solves them (pack --ids): ' + ', '.join(sorted(redo)))
    if left:
        print('%d items of the unit not read as they now stand' % len(left))
    return result


def accept(course, unit, ids, report, reader, extra=(), still=''):
    """The owner's override (2026-12-01): a blind read done outside pack/reveal/close counts. Marks are written as
    close writes them, so a later change to an item, key or page still sends it back to a reader."""
    unit, report = unit_name(unit), report.replace('\\', '/')
    if not (ROOT / report).is_file() or not report.startswith('docs/reviews/'):
        sys.exit('keyread: no report at %s (it belongs in docs/reviews/<course>/)' % report)
    if not reader.strip():
        sys.exit('keyread: name the reader')
    every = unit_items(course, unit)
    now = {r['item_id']: r for r in every if r['item_id'] in set(ids)}
    unknown = set(ids) - set(now)
    if not ids or unknown:
        sys.exit('keyread: not check items of this unit: ' + ', '.join(sorted(unknown) or ['(none given)']))
    on = {p: set(v) & set(now) for p, v in student_pages(course, unit, list(now.values()))[0].items()}
    for x in extra:                                    # page, or page:id1+id2 for the items that used it
        p, _, used = x.replace('\\', '/').partition(':')
        used = set(used.split('+')) if used else set(now)
        if not (ROOT / p).is_file() or used - set(now):
            sys.exit('keyread: no page at %s, or it names items not accepted here' % p)
        on.setdefault(p, set()).update(used)
    today = datetime.date.today().isoformat()
    run = 'owner-accept-%s-u%s-%s' % (course, unit, today)
    path = plans(course) / 'item-reads.csv'
    with safe_write.lock(path):
        old = {r['item_id']: r for r in read_csv(path)}
        for i, r in now.items():
            old[i] = dict(item_id=i, task=task_hash(course, r), key=key_hash(r), run=run, date=today,
                          pages='; '.join('%s=%s' % (p, mark_hash(ROOT / p, r, every))
                                          for p in sorted(on) if i in on[p]))
        safe_write.replace(path, dump(MARKS, [old[i] for i in sorted(old)]))
    left = unread(course, unit)
    result = 'pass' if not left and not still.strip() else 'incomplete'
    append(ROOT / 'data' / 'plans' / 'reads.csv', COLS, [dict(
        course=course, unit=unit, kind='key', date=today, result=result, cold='yes', report=report, run=run,
        open=still.strip())])
    print('%s unit %s: %s (%d items accepted from %s; %d of the unit not read as they now stand)' % (
        course, unit, result, len(now), reader.strip(), len(left)))
    return result


# ---------------------------------------------------------------- the status everything else asks for

def records():
    return read_csv(ROOT / 'data' / 'plans' / 'reads.csv')


def unread(course, unit):
    """The unit's check items not marked read at their present task, key, pages and sheets. It cannot see a change in
    which item scores what, when no task or key changes."""
    marks = {r['item_id']: r for r in read_csv(plans(course) / 'item-reads.csv')}
    every = unit_items(course, unit)
    marked = [r for r in every if r['item_id'] in marks]
    printed = student_pages(course, unit_name(unit), marked)[0] if marked else {}

    def same(r):
        m = marks.get(r['item_id'])
        seen = {x.rpartition('=')[0] for x in ((m or {}).get('pages') or '').split('; ') if x}
        if any(r['item_id'] in on and p not in seen for p, on in printed.items()):
            return False                                   # a page that prints it was added after the read
        return m and m['task'] == task_hash(course, r) and m['key'] == key_hash(r) and all(
            mark_state(ROOT / x.rpartition('=')[0], r, every, x.rpartition('=')[2]) != 'item'
            for x in (m.get('pages') or '').split('; ') if x)
    return [r['item_id'] for r in every if not same(r)]


def context(course, unit):
    """{page: {'context': [ids], 'edited': [ids]}} that wait for a delta read (2026-12-08, Lemay: two-way, whole page).
    context: items still read on their own block whose page changed around them; edited: items whose own block changed
    on a page that also prints read items, so the page around the edit is checked too."""
    marks = {r['item_id']: r for r in read_csv(plans(course) / 'item-reads.csv')}
    every = unit_items(course, unit)
    left = set(unread(course, unit))
    out = {}
    for r in every:
        m = marks.get(r['item_id'])
        for x in ((m or {}).get('pages') or '').split('; '):
            if not x:
                continue
            p, _, h = x.rpartition('=')
            st = mark_state(ROOT / p, r, every, h)
            if st == 'context' and r['item_id'] not in left:
                out.setdefault(p, {'context': [], 'edited': []})['context'].append(r['item_id'])
            elif st == 'item' and h.startswith('b'):
                out.setdefault(p, {'context': [], 'edited': []})['edited'].append(r['item_id'])
    return {p: v for p, v in out.items() if v['context']}


def git(*a):
    r = subprocess.run(['git', '-C', str(ROOT), *a], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout if r.returncode == 0 else None


def base_text(p, r, every, page):
    """(commit, text) of the newest committed version of page p whose page hash for item r is `page`, or (None, None)."""
    path = Path(p)
    for c in (git('log', '--format=%H', '-n', '40', '--', rel(path)) or '').split():
        t = git('show', '%s:%s' % (c, rel(path)))
        if t is None:
            continue
        keep = path.read_bytes()
        try:
            path.write_text(t, encoding='utf-8')
            if page_hash(path, r, every) == page:
                return c, t
        finally:
            path.write_bytes(keep)
    return None, None


def ctx_list(course, unit):
    """What a delta reader needs: each waiting page, its items, and the diff since the read (whole page given too)."""
    every = {r['item_id']: r for r in unit_items(course, unit)}
    marks = {r['item_id']: r for r in read_csv(plans(course) / 'item-reads.csv')}
    for p, v in sorted(context(course, unit).items()):
        i = v['context'][0]
        saved = dict(x.rpartition('=')[::2] for x in marks[i]['pages'].split('; ') if x)[p]
        c, _ = base_text(ROOT / p, every[i], list(every.values()), saved[1:].partition('.')[2] if saved.startswith('b') else saved)
        print('## %s\ncontext items: %s\nedited items: %s\nread at: %s\n' % (
            p, ', '.join(v['context']), ', '.join(v['edited']) or 'none', c or 'not found: read the whole page'))
        if c:
            print('```diff\n%s```\n' % (git('diff', c, '--', p) or '(no diff in git: the change is uncommitted)\n'))


def ctx_settle(course, unit, page, report, reopen=(), dry=False):
    """Record a delta read of one page: its context items keep their read at the page as it now stands; items named in
    reopen lose their mark and go back to a blind reader."""
    page = page.replace('\\', '/')
    if not (ROOT / report).is_file() or not report.replace('\\', '/').startswith('docs/reviews/'):
        sys.exit('keyread: no report at %s (it belongs in docs/reviews/<course>/)' % report)
    v = context(course, unit).get(page)
    if not v:
        sys.exit('keyread: no delta read is due on %s' % page)
    if set(reopen) - set(v['context']) - set(v['edited']):
        sys.exit('keyread: --reopen names items not on that page: ' + ', '.join(sorted(set(reopen) - set(v['context']))))
    if dry:
        print('%s (dry run): %d items would keep their read, %d reopened' % (
            page, len(v['context']) - len(set(reopen) & set(v['context'])), len(reopen)))
        return
    every = unit_items(course, unit)
    rows = {r['item_id']: r for r in every}
    path = plans(course) / 'item-reads.csv'
    with safe_write.lock(path):
        old = {r['item_id']: r for r in read_csv(path)}
        for i in v['context']:
            if i in reopen:
                old.pop(i, None)
                continue
            ps = [x.rpartition('=') for x in old[i]['pages'].split('; ') if x]
            old[i]['pages'] = '; '.join('%s=%s' % (q, mark_hash(ROOT / q, rows[i], every) if q == page else h)
                                        for q, _, h in ps)
        safe_write.replace(path, dump(MARKS, [old[i] for i in sorted(old)]))
    append(ROOT / 'data' / 'plans' / 'context-reads.csv', ['course', 'unit', 'page', 'date', 'kept', 'reopened', 'report'], [dict(
        course=course, unit=unit_name(unit), page=page, date=datetime.date.today().isoformat(),
        kept=' '.join(i for i in v['context'] if i not in reopen), reopened=' '.join(reopen), report=report)])
    print('%s: %d items keep their read, %d reopened' % (page, len(v['context']) - len(set(reopen) & set(v['context'])),
                                                        len(reopen)))


def migrate(course, dry=False):
    """One time (2026-12-08): rewrite old whole-page marks as per-item marks. A mark whose page is unchanged gets its
    block added. A mark whose page changed is matched to the committed page text it was read on; if the item's own
    block is the same today, it becomes a context mark (a delta read is due); otherwise it stays old and unread."""
    path = plans(course) / 'item-reads.csv'
    every_by_unit = {}
    for r in read_csv(plans(course) / 'items.csv'):
        if is_check(r):
            every_by_unit.setdefault(r.get('stretch'), []).append(r)
    days = {d['day']: (d.get('unit') or '').split('.')[0] for d in read_csv(plans(course) / 'days.csv')}
    counts = dict(same=0, context=0, item=0)
    with safe_write.lock(path):
        marks = read_csv(path)
        for m in marks:
            r, every = None, None
            for u, ev in every_by_unit.items():
                hit = [x for x in ev if x['item_id'] == m['item_id']]
                if hit:
                    r = hit[0]
                    every = unit_items(course, u if u != 'C' else days.get(r.get('day'), ''))
                    break
            if r is None:
                continue
            out = []
            for x in (m.get('pages') or '').split('; '):
                if not x:
                    continue
                p, _, h = x.rpartition('=')
                if h.startswith('b') and '.' in h:
                    out.append(x)
                    continue
                q = ROOT / p
                if page_hash(q, r, every) == h:
                    counts['same'] += 1
                    out.append('%s=b%s.%s' % (p, block_hash(q, r), h))
                    continue
                c, t = base_text(q, r, every, h) if q.suffix == '.md' else (None, None)
                if t is not None and sha(item_block(t, r['item_id']), *[file_hash(f) for f in links(q)]) == block_hash(q, r):
                    counts['context'] += 1
                    out.append('%s=b%s.%s' % (p, block_hash(q, r), h))
                else:
                    counts['item'] += 1
                    out.append(x)
            m['pages'] = '; '.join(out)
        if not dry:
            safe_write.replace(path, dump(MARKS, marks))
    print('%s: %d pages unchanged, %d now wait for a delta read, %d stay reopened' % (
        course, counts['same'], counts['context'], counts['item']))


def status(course, unit):
    """(state, why). state: pass, changed, fail, incomplete or none. Only pass counts as read."""
    unit = unit_name(unit)
    rows = [r for r in records() if r['course'] == course and r['kind'] == 'key' and unit_name(r['unit']) == unit]
    if not rows:
        return 'none', 'no recorded key read'
    r = rows[-1]
    if r['result'] != 'pass':
        return (r['result'] if r['result'] in RESULTS else 'incomplete'), r['open'] or 'see ' + r['report']
    if r['cold'] != 'yes' and not (r['cold'] == 'unstated' and not r['run']):
        return 'incomplete', 'the read was not fully cold (%s)' % r['cold']
    if r['run']:
        left = unread(course, unit)
        if left:
            return 'changed', '%d items changed or added since the read' % len(left)
        ctx = context(course, unit)
        if ctx:
            return 'changed', '%d pages changed around read items; a delta read of each is due (keyread.py ctx)' % len(ctx)
    return 'pass', r['report']


def course_checks(c):
    """(unread, all): the check questions no unit's read covers: stretch C, given on a written day with no unit in
    days.csv. They need their own read: pack <course> C."""
    owned = {r['day'] for r in read_csv(plans(c) / 'days.csv') if (r.get('unit') or '').strip()}
    written = {str(int(m.group(1))) for d in (ROOT / 'courses' / c).glob('*/d[0-9]*.md')
               if (m := re.match(r'd(\d+)$', d.stem))}
    ids = [r['item_id'] for r in unit_items(c, 'C') if r.get('day') in written - owned]
    return ([i for i in unread(c, 'C') if i in set(ids)] if ids else []), ids


def count_course(c):
    """({state: [written units]}, course check questions unread and in all) for one course; a written unit has at least
    one day page."""
    by, checks = {}, ([], [])
    if (plans(c) / 'days.csv').is_file():
        for u in sorted({int(m.group(1)) for d in (ROOT / 'courses' / c).glob('u*/d[0-9]*.md')
                         if (m := re.match(r'u0*(\d+)', d.parent.name))}):
            by.setdefault(status(c, str(u))[0], []).append(u)
        checks = course_checks(c)
    return c, by, len(checks[0]), len(checks[1])


def count(course=None):
    """Written units by key status: one line per course, then the total (four courses at a time). A unit's pass does not
    cover course check days that belong to no unit, so their unread questions are counted beside it."""
    states, total, left, asked = ('pass', 'fail', 'incomplete', 'changed', 'none'), {}, 0, 0
    cs = sorted(p.name for p in (ROOT / 'courses').iterdir() if p.is_dir() and course in (None, p.name))
    with concurrent.futures.ProcessPoolExecutor(4) as pool:
        for c, by, new, n in pool.map(count_course, cs):
            left, asked = left + new, asked + n
            for s, v in by.items():
                total[s] = total.get(s, 0) + len(v)
            if by:
                print('%-46s %2d of %2d pass  %s' % (c, len(by.get('pass', [])), sum(map(len, by.values())), '; '.join(
                    ['%s: %s' % (s, ', '.join(map(str, by[s]))) for s in states[1:] if s in by]
                    + (['course checks: %d of %d questions unread (pack %s C)' % (new, n, c)] if new else []))))
    print('written units: %d; %s' % (sum(total.values()), ', '.join('%s %d' % (s, total.get(s, 0)) for s in states)))
    print('course check questions outside every unit: %d; %d unread' % (asked, left))


def passed(course, unit):
    return status(course, unit)[0] == 'pass'


def plans_clean(course):
    """(clean, why) for the course's plan reads: at least one row, and the latest row of every part a pass."""
    last = {}
    for r in records():
        if r['course'] == course and r['kind'] == 'plan':
            last[r['unit']] = r
    if not last:
        return False, 'no recorded plan read'
    bad = ['%s: %s' % (k, r['open'] or r['result']) for k, r in last.items() if r['result'] != 'pass']
    return not bad, '; '.join(bad)


def record(a):
    if a.result not in RESULTS or a.cold not in COLD or a.kind not in ('key', 'plan'):
        sys.exit('keyread: result is one of %s, cold one of %s, kind key or plan' % (RESULTS, COLD))
    datetime.date.fromisoformat(a.date)
    if not (ROOT / a.report).is_file():
        sys.exit('keyread: no report at ' + a.report)
    if a.result == 'pass' and (a.open or a.cold in ('no', 'partial')):
        sys.exit('keyread: a pass has nothing open and was solved cold')
    if a.kind == 'key' and any(r['course'] == a.course and r['kind'] == 'key' and r['run']
                               and unit_name(r['unit']) == unit_name(a.unit) for r in records()):
        sys.exit('keyread: this unit has a blind read on record; only another one can change its result')
    append(ROOT / 'data' / 'plans' / 'reads.csv', COLS, [dict(
        course=a.course, unit=unit_name(a.unit), kind=a.kind, date=a.date, result=a.result, cold=a.cold,
        report=a.report.replace('\\', '/'), run='', open=a.open)])
    print('recorded: %s %s %s %s' % (a.course, a.kind, a.unit, a.result))


def settle(course, unit, point, report):
    """Close one open point of the unit's latest read. Every other point and every unread item stays open."""
    unit, report, point = unit_name(unit), report.replace('\\', '/'), point.strip()
    if not (ROOT / report).is_file() or not report.startswith('docs/reviews/'):
        sys.exit('keyread: no report at %s (it belongs in docs/reviews/<course>/)' % report)
    path = ROOT / 'data' / 'plans' / 'reads.csv'
    rows = [r for r in records() if r['course'] == course and r['kind'] == 'key' and unit_name(r['unit']) == unit]
    if not rows or not rows[-1]['run'] or rows[-1]['result'] != 'incomplete':
        sys.exit('keyread: only an incomplete blind read has a point to settle; a failed one needs a new read')
    last = rows[-1]
    first = {}
    for r in rows:
        first.setdefault(r['run'] or r['report'], r['report'])      # a run's first row is the read; later ones settle points
    if report in first.values():
        sys.exit('keyread: that report is the read itself; name the report that settles the point')
    points = [x for x in last['open'].split('; ') if x]
    if not point or point.startswith(NOTES) or point not in points:
        sys.exit('keyread: give one open point exactly. Open now:\n' + '\n'.join(
            x for x in points if not x.startswith(NOTES)))
    points.remove(point)
    left = unread(course, unit)
    result = 'pass' if not points and not left and last['cold'] == 'yes' else 'incomplete'
    append(path, COLS, [dict(last, unit=unit, date=datetime.date.today().isoformat(), result=result, report=report,
                             open='; '.join(points))])
    print('%s unit %s: %s (%d points still open, %d items not read as they now stand)' % (
        course, unit, result, len(points), len(left)))
    return result


def self_test():
    """Failed, incomplete, partly cold, missing, combined, newer and changed reads, and what the packet hides."""
    import contextlib
    from unittest.mock import patch

    def chunk(kind, data):
        return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))

    pixel = (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>2I5B', 1, 1, 8, 0, 0, 0, 0))
             + chunk(b'IDAT', zlib.compress(b'\0\xff')) + chunk(b'IEND', b''))

    def stub_browser(page, png):
        png.write_bytes(pixel)

    global ROOT
    keep = ROOT
    with tempfile.TemporaryDirectory() as t, patch(__name__ + '.screenshot', side_effect=stub_browser) as browser:
        ROOT = Path(t)
        c = 'demo-grade-1'
        pl, un = plans(c), ROOT / 'courses' / c / 'u01-1'
        pl.mkdir(parents=True)
        un.mkdir(parents=True)
        (ROOT / 'docs' / 'reviews' / c).mkdir(parents=True)
        for i in range(1, 6):
            (ROOT / 'docs/reviews' / c / ('r%d.md' % i)).write_text('x', encoding='utf-8')
        long = 'the river is north of the little town'
        box = dict(item_id='s01-X11c', check='practice', judged='teacher', path='')
        if not is_check(box) or any(is_check(dict(box, **x)) for x in (
                dict(item_id='s01-P11'), dict(path='spoken'), dict(judged=''), dict(check='example'))):
            sys.exit('self-test: Exit box items')
        if not all(is_check(dict(box, **x)) for x in (
                dict(item_id='s01-P4-X1'), dict(item_id='s02-G1', steps='Exit box: five pictures.'),
                dict(item_id='s01-P2-E', practice='Exit box; independent paper'),
                dict(item_id='s07-P1-exitbox'))):
            sys.exit('self-test: Exit box words')
        base = dict(stretch='1', unit='1.1', day='1', check='exit', figure='', path='', part='PARTLEAK', compute='1+1',
                    steps='STEPLEAK', samples='SAMPLELEAK', source='SOURCELEAK', practice='PRACTICELEAK')
        rows = [dict(base, item_id='X1', stem='Where is the river on the map?', answer=long),
                dict(base, item_id='X2', stem='What is one more than one?', answer='2'),
                dict(base, item_id='P1', check='practice', stem='no', answer='no'),
                dict(base, item_id='C1', stretch='C', check='end', stem='Name the shape shown here.', answer='square')]
        cols = list(base) + ['item_id', 'stem', 'answer']

        def write():
            (pl / 'items.csv').write_text(dump(cols, rows), encoding='utf-8')
        write()
        (pl / 'days.csv').write_text('day,unit,goal,codes\n1,1.1,Read a map,K.1\n', encoding='utf-8')
        (pl / 'wrongs.csv').write_text('item_id,shown,error,note\nX2,3,A,WRONGLEAK\n', encoding='utf-8')
        card = un / 'exit-01.md'
        card.write_text('---\npiece: blank\nteacher_note: NOTELEAK\n---\n# Card\n<!-- item: X1 -->\nWhere is the river on '
                        'the map?\n\nMap key: blue is water.\nAnswer: LINELEAK\n\n## Teacher-only key\nHEADLEAK\n\n## More\nshown\n',
                        encoding='utf-8')
        (un / 'key-01.md').write_text('Where is the river on the map? KEYLEAK', encoding='utf-8')
        (un / 'poster.md').write_text('---\npiece: blank\n---\nWhere is the river on the map? ' + long, encoding='utf-8')
        (un / 'd001.md').write_text('# Day 1\n## Teacher page\nWhat is one more than one? DAYLEAK\n## Student page\nWhat is '
                                    'one more than one?\n', encoding='utf-8')

        def refuses(fn, *a, **k):
            try:
                fn(*a, **k)
            except SystemExit:
                return True
            return False

        def fill(run, n=99):
            d = run_dir(run)
            rs = read_csv(d / 'answers.csv')
            for r in rs[:n]:
                r['answer'], r['method'] = 'mine', 'worked'
            (d / 'answers.csv').write_text(dump(['item_id', 'answer', 'method'], rs), encoding='utf-8')

        def rec(unit, result, cold='yes', n=1, still=''):
            record(argparse.Namespace(course=c, unit=unit, kind='key', date='2026-11-01', result=result, cold=cold,
                                      report='docs/reviews/%s/r%d.md' % (c, n), open=still))
        r1 = 'docs/reviews/%s/r1.md' % c
        assert status(c, 1)[0] == 'none' and not passed(c, 1)            # a report file alone is nothing
        rec('1', 'fail', 'no', still='exposed')
        assert status(c, 1)[0] == 'fail'
        rec('1', 'incomplete', 'partial')
        assert status(c, '01')[0] == 'incomplete'
        assert refuses(rec, '1', 'pass', 'partial') and refuses(rec, '1', 'pass', 'yes', 1, 'left')
        rec('1', 'pass', 'unstated')
        rec('2', 'pass', 'yes')                                          # one combined report, a row for each unit
        assert passed(c, 1) and passed(c, 2) and not passed(c, 3)
        rec('1', 'fail')
        assert not passed(c, 1)                                          # the latest row counts

        packet_svg = '<svg><path d="%s"/></svg>' % ('M 1 2 ' * 80)
        item_svg = '<svg><circle r="1"/></svg>'
        direction_svg = '<svg><circle r="2"/></svg>'
        sheet_svg = '<svg><circle r="3"/></svg>'
        linked_svg = '<svg><circle r="4"/></svg>\n'
        hidden_svg = '<svg><circle r="5"/></svg>'
        original_card = card.read_text(encoding='utf-8')
        card.write_text(original_card + packet_svg + '\n## Teacher notes\n' + hidden_svg, encoding='utf-8')
        rows[0]['figure'] = item_svg
        write()
        directions = ROOT / '_scratch' / 'directions.md'
        directions.parent.mkdir()
        directions.write_text(direction_svg, encoding='utf-8')
        source = un / 'picture-sheet.md'
        source.write_text(sheet_svg + '\n![map](drawings/river.svg)\n![key](key-map.svg)\n', encoding='utf-8')
        linked = un / 'drawings' / 'river.svg'
        linked.parent.mkdir()
        linked.write_text('<?xml version="1.0"?>\n' + linked_svg, encoding='utf-8')
        (un / 'key-map.svg').write_text('<svg><circle r="6"/></svg>', encoding='utf-8')
        (un / 'staff.md').write_text('---\naudience: teacher\n---\n<svg><circle r="7"/></svg>', encoding='utf-8')
        with (un / 'key-01.md').open('a', encoding='utf-8') as f:
            f.write('\n<svg><circle r="8"/></svg>')
        with (un / 'poster.md').open('a', encoding='utf-8') as f:
            f.write('\n<svg><circle r="9"/></svg>')
        expected = {sha(svg) + '.png' for svg in (packet_svg, item_svg, direction_svg, sheet_svg, linked_svg)}
        with contextlib.redirect_stdout(io.StringIO()) as seen:
            assert draw_unit(c, 1, directions) == 0
            assert draw_unit(c, 1, directions) == 0
        assert seen.getvalue().splitlines() == ['made 5, already there 0, failed 0', 'made 0, already there 5, failed 0']
        assert {p.name for p in picture_cache().iterdir()} == expected
        assert not (ROOT / '_scratch' / 'keyread').exists()
        assert browser.call_count == 5

        with contextlib.redirect_stdout(io.StringIO()):
            audit = pack(c, 1, directions=directions)
        d = run_dir(audit)
        packet = (d / 'packet.md').read_text(encoding='utf-8')
        for svg in (packet_svg, item_svg, direction_svg):
            assert rel(d / 'pictures' / (sha(svg) + '.png')) in packet
        with contextlib.redirect_stdout(io.StringIO()) as seen:
            view(audit, rel(source))
            view(audit, rel(linked))
        assert rel(d / 'pictures' / (sha(linked_svg) + '.png')) in seen.getvalue()
        assert rel(d / 'pictures' / (sha(sheet_svg) + '.png')) in seen.getvalue()
        assert 'key-map.svg, look at it' not in seen.getvalue()
        assert refuses(view, audit, rel(un / 'key-map.svg'))
        assert browser.call_count == 5
        assert not list(picture_cache().glob('.*.tmp')) and not list((d / 'pictures').glob('.*.tmp'))

        # A photo is shown only when a page the run showed links to it: never by name alone, from a staff page or a key.
        photos = [un / n for n in ('photo.jpg', 'other.jpg', 'key-photo.jpg', 'staff-photo.jpg')]
        for f in photos:
            f.write_bytes(b'photo')
        album, staff = un / 'album.md', un / 'staff-album.md'
        album.write_text('# Album\n\n![a](photo.jpg)\n\n![k](key-photo.jpg)\n', encoding='utf-8')
        staff.write_text('---\naudience: teacher\n---\n![s](staff-photo.jpg)\n', encoding='utf-8')
        assert refuses(view, audit, rel(photos[0]))
        with contextlib.redirect_stdout(io.StringIO()):
            view(audit, rel(album))
        assert refuses(view, audit, rel(staff))
        item = state(audit)['items'][0]
        with contextlib.redirect_stdout(io.StringIO()) as seen:
            view(audit, rel(photos[0]), [item])
        assert seen.getvalue().strip() == '[Picture, look at it: %s]' % rel(photos[0])
        assert state(audit)['pages'][rel(photos[0])] == {item: file_hash(photos[0])}
        for f in photos[1:] + [un / 'missing.jpg']:
            assert refuses(view, audit, rel(f)), f.name
        photos[0].write_bytes(b'changed')
        assert refuses(view, audit, rel(photos[0]), [item])
        for f in photos + [album, staff]:
            f.unlink()

        changed_svg = linked_svg.replace('r="4"', 'r="10"')
        changed = sha(changed_svg) + '.png'
        linked.write_text(changed_svg, encoding='utf-8')
        with contextlib.redirect_stdout(io.StringIO()) as seen:
            view(audit, rel(linked))
        assert changed in seen.getvalue() and browser.call_count == 6
        assert png_bytes(d / 'pictures' / changed) == pixel and not (picture_cache() / changed).exists()
        browser.side_effect = lambda page, png: png.write_bytes(pixel[:-2])
        with contextlib.redirect_stdout(io.StringIO()) as seen:
            assert draw_unit(c, 1, directions) == 1
        assert seen.getvalue().strip() == 'made 0, already there 4, failed 1'
        assert not (picture_cache() / changed).exists()
        for bad_png in (b'not a PNG', pixel[:-2]):
            (picture_cache() / changed).write_bytes(bad_png)
            (d / 'pictures' / changed).unlink(missing_ok=True)
            calls = browser.call_count
            assert draw(changed_svg, d) == 'not drawn; open ' + rel(d / 'pictures' / Path(changed).with_suffix('.html'))
            assert browser.call_count == calls + 1 and not (d / 'pictures' / changed).exists()
        browser.side_effect = stub_browser
        with contextlib.redirect_stdout(io.StringIO()) as seen:
            assert draw_unit(c, 1, directions) == 0
        assert seen.getvalue().strip() == 'made 1, already there 4, failed 0'
        assert png_bytes(picture_cache() / changed) == pixel
        card.write_text(original_card, encoding='utf-8')
        rows[0]['figure'] = ''
        write()

        run = pack(c, 1)
        pk = (run_dir(run) / 'packet.md').read_text(encoding='utf-8')
        assert 'LEAK' not in pk and long not in pk, pk
        assert 'Map key: blue is water' in pk and 'shown' in pk and 'C1' in pk and 'P1' not in pk
        assert 'What is one more than one?' in pk and 'poster.md' not in pk
        assert refuses(view, run, 'courses/%s/u01-1/key-01.md' % c) and refuses(view, run, 'data/plans/%s/items.csv' % c)
        assert refuses(view, run, 'courses/%s/u01-1/poster.md' % c)
        tx = ROOT / 'courses' / c / 'texts'
        tx.mkdir()
        for n, body in (('marked', '## Reading notes\nTXLEAK\n<!-- reading-text:start -->\n## Part 1\nstory\n'
                                   '<!-- reading-text:end -->\n## Reserved\nTXLEAK\n<!-- reserved-text:start -->\n'
                                   'passage\n<!-- reserved-text:end -->\n## Teacher notes\nTXLEAK\n'),
                        ('headed', '## Reading notes\nTXLEAK\n## Text\nstory\n## Reserved companion\npassage\n## Sources\nTXLEAK\n'),
                        ('loose', 'Teacher note. TXLEAK\n## Chapter 1\nstory\n')):
            (tx / (n + '.md')).write_text('---\ntitle: TXLEAK\n---\n' + body, encoding='utf-8')
        for n in ('marked', 'headed'):                                   # student text only, reserved passages too
            got = blind(tx / (n + '.md'))
            assert 'LEAK' not in got and 'story' in got and 'passage' in got and not no_text(tx / (n + '.md')), got
        assert 'Part 1' in blind(tx / 'marked.md')
        two = dict(text_id='marked headed')
        assert [p.stem for p in text_paths(c, two)] == ['marked', 'headed']
        was = task_hash(c, two)
        (tx / 'headed.md').write_text('## Text\nnew story\n', encoding='utf-8')
        assert task_hash(c, two) != was                                  # any of its texts counts
        assert no_text(tx / 'loose.md') and refuses(view, run, 'courses/%s/texts/loose.md' % c)
        assert refuses(reveal, run)                                      # nothing answered
        fill(run, 1)
        assert refuses(reveal, run) and refuses(close, run, r1)          # part answered
        fill(run)
        reveal(run)
        rv = (run_dir(run) / 'reveal.md').read_text(encoding='utf-8')
        assert 'SAMPLELEAK' in rv and 'WRONGLEAK' in rv and 'poster.md' in rv
        good = (run_dir(run) / 'answers.csv').read_text(encoding='utf-8')
        (run_dir(run) / 'answers.csv').write_text(good.replace('mine', 'copied'), encoding='utf-8')
        assert refuses(close, run, r1)                                   # answers edited after the lock
        (run_dir(run) / 'answers.csv').write_text(good, encoding='utf-8')
        assert refuses(close, run, 'docs/reviews/none.md') and refuses(close, run, r1)   # no report; an old report
        rows[1]['answer'] = 'two'                                        # a key fixed to agree: fine
        rows[0]['stem'] = 'Where does the map show the river?'           # a new task: needs a new reader
        write()
        assert close(run, 'docs/reviews/%s/r2.md' % c) == 'incomplete' and unread(c, 1) == ['X1']
        assert refuses(close, run, 'docs/reviews/%s/r3.md' % c) and refuses(rec, '1', 'pass')
        run = pack(c, 1, changed=True)
        assert state(run)['items'] == ['X1']
        fill(run)
        reveal(run)
        assert close(run, 'docs/reviews/%s/r3.md' % c, bad=['X1']) == 'fail' and not passed(c, 1)
        run = pack(c, 1, ids=['X1', 'X2'])
        fill(run)
        reveal(run)
        assert refuses(close, run, 'docs/reviews/%s/r5.md' % c, exposed=['X7'])
        assert close(run, 'docs/reviews/%s/r5.md' % c, exposed=['X1']) == 'incomplete' and unread(c, 1) == ['X1']
        assert records()[-1]['cold'] == 'partial' and not passed(c, 1)   # an answer seen early is not a cold solve
        run = pack(c, 1, ids=['X1'])
        fill(run)
        reveal(run)
        assert close(run, 'docs/reviews/%s/r4.md' % c) == 'pass' and passed(c, 1)
        assert refuses(pack, c, 1, changed=True)
        svg = un / 'my map.svg'                                             # pages, sheets and linked pictures count
        svg.write_text('<svg>one</svg>', encoding='utf-8')
        face = 'Where does the map show the river?\n\nWhat is one more than one?\n'
        card.write_text(face, encoding='utf-8')
        sheet = un / 'sheet.md'
        sheet.write_text('A source sheet.\n![map](my map.svg)\n', encoding='utf-8')
        run = pack(c, 1, ids=['X1', 'X2'])
        assert refuses(view, run, rel(sheet), ['X7'])
        assert norm('C&#x27;s key') == norm("C's key")                  # a page may print a mark as an HTML code
        with contextlib.redirect_stdout(io.StringIO()) as seen:
            view(run, rel(sheet), ['X1'])
        assert 'Linked picture my map.svg' in seen.getvalue()
        fill(run)
        reveal(run)
        before = state(run)['pages']
        assert refuses(view, run, rel(sheet), ['X2']) and state(run)['pages'] == before     # no link after reveal
        with contextlib.redirect_stdout(io.StringIO()):
            view(run, rel(sheet))
        (ROOT / 'docs/reviews' / c / 'r6.md').write_text('x', encoding='utf-8')
        assert close(run, 'docs/reviews/%s/r6.md' % c) == 'pass' and passed(c, 1)
        svg.write_text('<svg>two</svg>', encoding='utf-8')
        assert unread(c, 1) == ['X1'] and status(c, 1)[0] == 'changed'   # only the item that uses the sheet
        svg.write_text('<svg>one</svg>', encoding='utf-8')
        assert passed(c, 1)
        rows[1]['stem'] = 'What is one more than two?'                   # a neighbour's stem, on the same card
        write()
        card.write_text(face.replace('than one', 'than two'), encoding='utf-8')
        assert unread(c, 1) == ['X2']
        card.write_text(face.replace('than one', 'than two') + 'A new hint.\n', encoding='utf-8')
        assert unread(c, 1) == ['X2']                                    # text around X1 only: a delta read, not a reread
        assert context(c, 1) == {rel(card): {'context': ['X1'], 'edited': []}}
        rows[1]['stem'] = 'What is one more than one?'
        write()
        card.write_text(face, encoding='utf-8')
        assert passed(c, 1)
        card.unlink()
        assert unread(c, 1) == ['X1', 'X2']                              # a page that is gone
        card.write_text(face, encoding='utf-8')
        (un / 'd002.md').write_text('# Day 2\n## Teacher page\nGive [[X1]]. DAYLEAK\n## Student page\n[[X2]]\nShow it.\n',
                                    encoding='utf-8')                    # an item printed by its id
        assert unread(c, 1) == ['X2']                                    # a page added after the read
        said = ROOT / 'said.md'
        said.write_text('Hold up the card. ' + long, encoding='utf-8')
        assert refuses(pack, c, 1, ['X1', 'X2'], False, str(said))       # directions that print an answer
        said.write_text('Hold up the card.', encoding='utf-8')
        run = pack(c, 1, ids=['X1', 'X2'], directions=str(said))
        assert 'Hold up the card.' in (run_dir(run) / 'packet.md').read_text(encoding='utf-8')
        day2 = 'courses/%s/u01-1/d002.md' % c
        assert list(state(run)['pages'][day2]) == ['X2']
        assert 'Show it.' in (run_dir(run) / 'packet.md').read_text(encoding='utf-8')
        st = state(run)                                                  # a run that was not shown that page
        st['pages'].pop(day2)
        save(st)
        fill(run)
        reveal(run)
        (ROOT / 'docs/reviews' / c / 'r7.md').write_text('x', encoding='utf-8')
        assert close(run, 'docs/reviews/%s/r7.md' % c) == 'incomplete' and unread(c, 1) == ['X2']
        (un / 'd002.md').unlink()
        run = pack(c, 1, ids=['X2'])
        fill(run)
        reveal(run)
        (ROOT / 'docs/reviews' / c / 'r8.md').write_text('x', encoding='utf-8')
        assert close(run, 'docs/reviews/%s/r8.md' % c) == 'pass'
        run = pack(c, 1, ids=['X2'])                                     # an item the reader could not solve
        fill(run)
        reveal(run)
        (ROOT / 'docs/reviews' / c / 'r9.md').write_text('x', encoding='utf-8')
        assert close(run, 'docs/reviews/%s/r9.md' % c, unsolved=['X2']) == 'incomplete' and unread(c, 1) == ['X2']
        assert 'not solved: X2' in status(c, 1)[1]
        run = pack(c, 1, ids=['X2'])
        fill(run)
        reveal(run)
        (ROOT / 'docs/reviews' / c / 'r10.md').write_text('x', encoding='utf-8')
        assert close(run, 'docs/reviews/%s/r10.md' % c) == 'pass'
        lone = un / 'conference.md'                                      # a teacher note on a page named like a card
        lone.write_text('---\npiece: story\n---\n# Prompts\n\nTeacher only. Seven tabs.\n', encoding='utf-8')
        assert not refusal(lone) and 'Seven' not in blind(lone)
        lone.write_text('# Prompts\n\nTeacher only. Seven\ntabs.\n\nCount the tabs.\n', encoding='utf-8')
        assert 'Count' in blind(lone) and 'Seven' not in blind(lone) and blind(lone).count('tabs') == 1
        lone.unlink()
        td = ROOT / 'courses' / c / 'texts'                              # sections that would be left out
        td.mkdir(exist_ok=True)
        book = td / 'zz-parts.md'
        book.write_text('## Reading notes\n\nNotes.\n\n## Text\n\n## Part 1\n\nOnce.\n\n## Reserved: A card\n\nCard.\n', encoding='utf-8')
        assert no_text(book)
        book.write_text('## Reading notes\n\nNotes.\n\n## Text\n\n<!-- reading-text:start -->\n## Part 1\n\nOnce.\n'
                        '<!-- reading-text:end -->\n', encoding='utf-8')
        assert not no_text(book) and 'Once.' in blind(book) and 'Notes.' not in blind(book)
        book.unlink()
        assert sha('a\r\nb') == sha('a\nb') != sha('a b')
        rows[1]['samples'] = 'new'
        write()
        assert status(c, 1)[0] == 'changed' and not passed(c, 1)
        rows[1]['samples'] = 'SAMPLELEAK'
        rows.append(dict(base, item_id='X9', stem='One more new item here.', answer='x'))
        write()
        assert status(c, 1)[0] == 'changed'                              # an added item
        run = pack(c, 1, changed=True)
        (un / 'exit-01.md').write_text('Where does the map show the river?\n', encoding='utf-8')
        assert state(run)['items'] == ['X9']
        assert not plans_clean(c)[0]

        def refused(f, *a):
            try:
                f(*a)
            except SystemExit:
                return True
            return False
        (ROOT / 'docs/reviews' / c / 'settled.md').write_text('x', encoding='utf-8')
        s = 'docs/reviews/%s/settled.md' % c
        row = dict([r for r in records() if r['course'] == c and r['kind'] == 'key' and r['run']][-1],
                   result='incomplete', cold='yes', open='First point.; Second point.; ' + NOTES[2] + 'X9')
        reads = ROOT / 'data' / 'plans' / 'reads.csv'
        append(reads, COLS, [row])
        assert refused(settle, c, 1, 'A point nobody left.', s)          # not an open point
        assert refused(settle, c, 1, NOTES[2] + 'X9', s)                 # only a new read clears an unsolved item
        assert refused(settle, c, 1, 'First point.', row['report'])      # the read cannot settle itself
        assert refused(settle, c, 1, 'First point.', 'docs/nothing.md')
        assert settle(c, 1, 'First point.', s) == 'incomplete'           # others stay open, so it cannot pass
        assert records()[-1]['open'] == 'Second point.; ' + NOTES[2] + 'X9' and not passed(c, 1)
        append(reads, COLS, [dict(row, open='Second point.')])
        assert unread(c, '1') and settle(c, 1, 'Second point.', s) == 'incomplete'      # an unread item stays unread
        append(reads, COLS, [dict(row, result='fail', open='Second point.')])
        assert refused(settle, c, 1, 'Second point.', s)                 # a failed read needs a new one
        seen, seen_ctx = globals()['unread'], globals()['context']
        globals()['unread'] = lambda *a: []
        globals()['context'] = lambda *a: {}
        try:
            append(reads, COLS, [dict(row, cold='partial', open='Second point.')])
            assert settle(c, 1, 'Second point.', s) == 'incomplete'      # not fully cold
            append(reads, COLS, [dict(row, open='Second point.')])
            assert settle(c, 1, 'Second point.', s) == 'pass' and passed(c, 1)
        finally:
            globals()['unread'], globals()['context'] = seen, seen_ctx

        # The same mixed card can enter through a printed item, a view, or draw's cache scan.
        ask = '**Ask:** "Which turn reaches the pond?"'
        rubric = ' Score route and destination separately, as present or not present.'
        suffix = ' On paper, draw your route.'
        story = td / 'pond.md'
        story.write_text('## Text\nPage 1. Jo starts at the gate.\nPage 2. Jo reaches the pond.\n', encoding='utf-8')
        ref = 'Pond, pages 1 to 2, read aloud twice'
        gloss = ': the beginning (Jo starts) and the ending (Jo arrives)'
        rows[0].update(stem=ask + rubric + suffix, text_ref=ref + gloss, text_id='pond')
        cols.extend(['text_ref', 'text_id'])
        write()
        (un / 'prompt.md').write_text(ask + suffix, encoding='utf-8')
        student_record = un / 'record.md'
        student_record.write_text('## Map record\n[[X1]]\n' + ask + ' Right: west. Wrong: east.' + suffix
                                  + '\n| Day | Distance |\n|---|---|\n| Two | 5 |\n' + sheet_svg, encoding='utf-8')
        private = un / 'record-continuation.md'
        private.write_text('Use **2** for complete, **1** for partial and **0** for absent.\n'
                           '| Day | Component marks | Pending |\n|---|---|---|\n| 1 | ___ | ___ |\n' + hidden_svg,
                           encoding='utf-8')
        staff_log = un / 'device-log.md'
        staff_log.write_text('Use pupil codes and keep this log restricted.\n| Pupil code | Reopened save |\n',
                             encoding='utf-8')
        # Even a key that the new filter could cut must keep the existing full-answer refusal.
        (un / 'long-card.md').write_text('[[X1]]\n' + ask + ' Right: ' + long + '. Wrong: east.', encoding='utf-8')
        with contextlib.redirect_stdout(io.StringIO()):
            assert draw_unit(c, 1) == 0
            check_run = pack(c, 1, ['X1'])
        check_packet = (run_dir(check_run) / 'packet.md').read_text(encoding='utf-8')
        assert state(check_run)['items'] == ['X1'] and 'long-card.md' not in check_packet
        assert rel(un / 'prompt.md') in state(check_run)['pages']
        assert ref in check_packet and gloss not in check_packet and 'text_id: pond' in check_packet
        assert rubric not in check_packet and ask + suffix in check_packet
        assert card_text(ask + ' Accept either position with its matching reason.' + suffix) == ask + suffix
        choices = ask + ' Right: a pond. Left: a hill.'
        assert card_text(choices) == choices
        assert card_text(ask + ' Right: west.\n\nAn eastward turn is error C.' + suffix) == ask + suffix
        assert private.name not in check_packet and staff_log.name not in check_packet
        assert refuses(view, check_run, rel(private)) and refuses(view, check_run, rel(staff_log))
        staff_log.write_text(staff_log.read_text(encoding='utf-8') + '\n## Student sheet\n[[X1]]\nMeasure the route.\n',
                             encoding='utf-8')
        assert not refusal(staff_log) and 'Measure the route.' in blind(staff_log) and 'restricted' not in blind(staff_log)
        assert refuses(view, check_run, rel(un / 'long-card.md'))
        with contextlib.redirect_stdout(io.StringIO()) as seen:
            view(check_run, rel(student_record), ['X1'])
        for output in (check_packet, seen.getvalue()):
            assert ask + suffix in output and '| Two | 5 |' in output and sha(sheet_svg) + '.png' in output
            assert 'Right: west' not in output and 'Wrong: east' not in output
        assert png_bytes(picture_cache() / (sha(sheet_svg) + '.png')) and not (picture_cache() / (sha(hidden_svg) + '.png')).exists()
        with contextlib.redirect_stdout(io.StringIO()) as seen:
            view(check_run, rel(story), ['X1'])
        assert 'Jo starts at the gate' in seen.getvalue() and 'Jo reaches the pond' in seen.getvalue()
        assert dict(item_fields(c, dict(rows[0], text_id='missing')))['text_ref'] == ref + gloss
        assert dict(item_fields(c, dict(rows[0], text_ref='Page 2, cover its picture')))['text_ref'] == 'Page 2, cover its picture'
        illustrated_ref = ref + ': the beginning (' + item_svg + ') and the ending (Jo arrives)'
        assert dict(item_fields(c, dict(rows[0], text_ref=illustrated_ref)))['text_ref'] == illustrated_ref
    ROOT = keep
    # blind view headings and lines (2026-12-01): a child-facing heading that only contains "answer" or "scor" stays;
    # key headings and "Right answer:" lines go
    for t in ('Day 6 exit card: answering what was said', 'Cycle 2 written check (day 10, 15 minutes, unscored)',
              'Key cards for the children\'s models'):
        assert not KEYHEAD.search(t), t
    for t in ('Key for the sorting table', 'Answer key', 'Key (teacher)', 'Scoring', 'Look-fors'):
        assert KEYHEAD.search(t), t
    assert KEYLINE.match('**Right answer:** The gannet.') and not KEYLINE.match('Answer your assigned card.')
    print('keyread self-test: ok')


def main():
    if '--self-test' in sys.argv:
        return self_test()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('draw')
    p.add_argument('course')
    p.add_argument('unit')
    p.add_argument('--directions', default='')
    p = sub.add_parser('pack')
    p.add_argument('course')
    p.add_argument('unit')
    g = p.add_mutually_exclusive_group()
    g.add_argument('--ids', default='')
    g.add_argument('--changed', action='store_true')
    p.add_argument('--directions', default='')
    p = sub.add_parser('view')
    p.add_argument('run')
    p.add_argument('file')
    p.add_argument('--for', dest='used', required=True)
    p = sub.add_parser('reveal')
    p.add_argument('run')
    p = sub.add_parser('close')
    p.add_argument('run')
    p.add_argument('--report', required=True)
    p.add_argument('--bad', default='')
    p.add_argument('--exposed', default='')
    p.add_argument('--unsolved', default='')
    p.add_argument('--open', default='')
    p = sub.add_parser('record')
    p.add_argument('course')
    p.add_argument('unit')
    for k in ('kind', 'date', 'result', 'cold', 'report'):
        p.add_argument('--' + k, required=True)
    p.add_argument('--open', default='')
    p = sub.add_parser('settle')
    p.add_argument('course')
    p.add_argument('unit')
    p.add_argument('--point', required=True)
    p.add_argument('--report', required=True)
    p = sub.add_parser('accept')
    p.add_argument('course')
    p.add_argument('unit')
    p.add_argument('--ids', required=True)
    p.add_argument('--report', required=True)
    p.add_argument('--reader', required=True)
    p.add_argument('--pages', default='')
    p.add_argument('--open', default='')
    p = sub.add_parser('ctx')
    p.add_argument('what', choices=('list', 'settle', 'migrate'))
    p.add_argument('course')
    p.add_argument('unit', nargs='?', default='')
    p.add_argument('--page', default='')
    p.add_argument('--report', default='')
    p.add_argument('--reopen', default='')
    p.add_argument('--dry-run', action='store_true')
    p = sub.add_parser('status')
    p.add_argument('course', nargs='?')
    p = sub.add_parser('count', help='written units by key status, one line per course')
    p.add_argument('course', nargs='?')
    a = ap.parse_args()
    ids = lambda s: [x.strip() for x in s.split(',') if x.strip()]  # noqa: E731
    if a.cmd == 'draw':
        sys.exit(draw_unit(a.course, a.unit, a.directions))
    elif a.cmd == 'pack':
        pack(a.course, a.unit, ids(a.ids), a.changed, a.directions)
    elif a.cmd == 'view':
        view(a.run, a.file, [] if a.used == 'none' else ids(a.used))
    elif a.cmd == 'reveal':
        reveal(a.run)
    elif a.cmd == 'close':
        close(a.run, a.report, ids(a.bad), a.open, ids(a.exposed), ids(a.unsolved))
    elif a.cmd == 'record':
        record(a)
    elif a.cmd == 'accept':
        accept(a.course, a.unit, ids(a.ids), a.report, a.reader, ids(a.pages), a.open)
    elif a.cmd == 'count':
        count(a.course)
    elif a.cmd == 'settle':
        settle(a.course, a.unit, a.point, a.report)
    elif a.cmd == 'ctx':
        if a.what == 'list':
            ctx_list(a.course, a.unit)
        elif a.what == 'settle':
            ctx_settle(a.course, a.unit, a.page, a.report, ids(a.reopen), a.dry_run)
        else:
            migrate(a.course, a.dry_run)
    else:
        for c in sorted({r['course'] for r in records()} if not a.course else {a.course}):
            us = sorted({(r.get('unit') or '').split('.')[0] for r in read_csv(plans(c) / 'days.csv')} - {''},
                        key=lambda x: (not x.isdigit(), int(x) if x.isdigit() else 0))
            for u in us:
                print('%-32s u%-3s %-10s %s' % ((c, u) + tuple(status(c, u))))
            ok, why = plans_clean(c)
            print('%-32s plan %-9s %s' % (c, 'pass' if ok else 'open', why))


if __name__ == '__main__':
    main()
