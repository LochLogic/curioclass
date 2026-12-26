r"""Read stamps: a passed read is tied to the exact text of the files it read, the way keyread.py ties key reads to items.

    python -X utf8 scripts/stamp.py add <node> --report <docs/reviews/...md> --reader "who" [--files f ...]
    python -X utf8 scripts/stamp.py check <node> ...        stamped and unchanged, changed since, or never stamped
    python -X utf8 scripts/stamp.py status [--layer L]      every done node of a layer: stamped, changed or bare
    python -X utf8 scripts/stamp.py would-flip              the done cells whose stamp does not hold (not green under STRICT)
    python -X utf8 scripts/stamp.py queue                   those cells as read-queue lines, go-live order (see queue())
    python -X utf8 scripts/stamp.py line "<queue line>"     JSON: the nodes a line stamps and the hash of each file now
    python -X utf8 scripts/stamp.py accept <report> --reader "who" [--final]   file a runner report and stamp it
    python -X utf8 scripts/stamp.py --self-test

Owner, 2026-12-01: only sections were green on a check tied to the text; days, unit plans, frames, scopes and
sequences and progressions were hand flags (flow-status.csv) or "a report exists", and editing the content never
turned them back. A stamp records, for one plan-flow node, the files a passing read covered and a hash of each. The
node is green only while every file still has that hash.

Nodes and their files (FILES): unit:<course>:<n> docs/courses/<course>/sNN.md; frame:<course> frame.md;
ss:<course> scope-and-sequence.md; prog:<subject>:<grade> that grade's rows of data/progressions/<file>.csv (PROG_FILES; a
"#K" path hashes only grade K's rows); day:<course>:<n>
courses/<course>/u*/dNNN.md. --files adds or replaces the list (a read that covered more, such as a day's cards).

Stamps: data/plans/stamps.csv, append-only (node, files, hashes, date, report, reader); the latest row per node counts.
Written only by `add`, never by hand. A report under docs/reviews/ is required.

STRICT (below) is on since 2026-12-01 (owner approved, later.csv L182). A flow-status "done" for these layers, and a
written day, is green (d) only while the node's stamp holds; otherwise it shows the step it is really at:
w written, waiting for a read (never stamped), c changed since its read (stamped, a file differs since). Off, the
plan flow shows what it showed before (a hand "done" green, a day green once its grade has a sample report).
`would-flip` lists the cells STRICT keeps off green; `queue` turns them into read lines for the Codex runner.
"""
import argparse
import csv
import datetime as dt
import glob
import hashlib
import io
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAMPS = ROOT / 'data' / 'plans' / 'stamps.csv'
# Lemay, 2026-12-10: once data/plans/stamps.d/ exists, each record call writes its own small file there instead of
# appending to stamps.csv, so pull requests that each add reads never conflict on one shared last line. stamps.csv
# keeps every older row and is read first; the stamps.d files follow in name order (UTC time first in the name).
STAMPS_D_REL = 'data/plans/stamps.d'
COLS = ['node', 'files', 'hashes', 'date', 'report', 'reader', 'result',   # result: pass, or fail (since 2026-12-01)
        'kind', 'anchor', 'parents',   # course chain (scripts/chain.py, 2026-12-02): read kind, anchor, parent anchors
        'keys',                        # day files: their hashes with the day number left out (moved, not changed)
        'trust']                       # chain nodes: 'final' for a trusted final read (chain.py, 2026-12-03), else ''
STRICT = True
LAYERS = ('unit', 'frame', 'ss', 'prog', 'day')


# plan-flow subject slug -> progression files under data/progressions/ (a slug not named here is its own file name)
PROG_FILES = {'english-language-arts': ('ela',), 'health-and-pe': ('health', 'physical-education'),
              'social-and-emotional-learning': ('sel',), 'english-language-development': ('eld',),
              'library-and-research-skills': ('library',), 'career-and-technical-education': ('cte',),
              'world-languages': ('spanish',), 'arts-and-music': ('arts',)}


def files_of(node):
    """The files a node's read covers by default, repo-relative, or [] for a node this tool does not know."""
    p = node.split(':')
    if p[0] == 'unit' and len(p) == 3 and p[2].isdigit():
        return ['docs/courses/%s/s%02d.md' % (p[1], int(p[2]))]
    if p[0] == 'frame' and len(p) == 2:
        return ['docs/courses/%s/frame.md' % p[1]]
    if p[0] == 'ss' and len(p) == 2:
        import chain                          # a scope and sequence includes its course's days.csv
        return ['docs/courses/%s/scope-and-sequence.md' % p[1]] + \
            ([days_spec(p[1])] if chain.is_chain(p[1]) or (ROOT / ('data/plans/%s/days.csv' % p[1])).exists() else [])
    if p[0] == 'prog' and len(p) == 4:                  # prog:<subject>:<band>:<strand>, a chain course's slice
        import chain
        return chain.slice_files(p[1], p[2], p[3])
    if p[0] == 'section' and len(p) == 3:
        import chain
        return chain.section_files(p[1], p[2])
    if p[0] == 'prog' and len(p) in (2, 3):
        return ['data/progressions/%s.csv%s' % (f, '#' + p[2] if len(p) == 3 else '') for f in PROG_FILES.get(p[1], (p[1],))]
    if p[0] == 'day' and len(p) == 3 and p[2].isdigit():
        hits = sorted(glob.glob(str(ROOT / 'courses' / p[1] / 'u*' / ('d%03d.md' % int(p[2])))))
        return [Path(h).relative_to(ROOT).as_posix() for h in hits]
    return []


def _path(rel):
    return ROOT / rel.split('#')[0]


# A scope's days.csv columns that the layers below write (2026-12-13): the section and day writers fill `shows`, the
# goal-to-item trace, as items come to exist. A scope read never judges it, so a scope's stamp leaves it out and
# writing days no longer turns the scope (and the chain under it) red. Old rows keep their whole-file hash.
# 2026-12-15: every written-day column (data/plans/README.md: the scope's own are day,stretch,unit,kind,goal,skills,
# codes,assess,school_day,note,retrieves) is the section layer's: a unit's data job adds them to the whole file, which
# reopened every chain course's scope at its first unit (PE and ELD K-2 proof units). `chain.py regreen` re-spells a
# held scope stamp to this list with no read.
LOWER_COLS = ('shows', 'tools', 'supplies', 'safety', 'opens', 'opens_min', 'holds', 'by_hand', 'exit', 'check_min',
              'tool', 'mark', 'tool_use', 'tool_min', 'leans_on')


def drop_columns(data, cols):
    """CSV bytes without the named columns (rows kept, written back the same way stamp hashes a slice)."""
    rd = list(csv.reader(io.StringIO(data.decode('utf-8-sig'))))
    if not rd:
        return data
    keep = [i for i, h in enumerate(rd[0]) if h not in cols]
    out = io.StringIO()
    csv.writer(out, lineterminator='\n').writerows([[r[i] if i < len(r) else '' for i in keep] for r in rd])
    return out.getvalue().encode('utf-8')


def days_spec(course):
    """The stamp spelling of a course's days.csv as its scope read covers it."""
    return 'data/plans/%s/days.csv#-%s' % (course, ','.join(LOWER_COLS))


def file_hash(rel):
    """A hash of the file, line endings ignored. 'x.csv#K' hashes only the header and the rows whose grade is K, so an
    edit to one grade of a progression leaves the other grades' stamps holding."""
    f = _path(rel)
    if not f.exists():
        return 'missing'
    data = f.read_bytes().replace(b'\r\n', b'\n')
    if '#' in rel and rel.split('#', 1)[1].startswith('-'):   # 'days.csv#-shows': the file without those columns
        data = drop_columns(data, rel.split('#', 1)[1][1:].split(','))
    elif '#' in rel and '=' in rel.split('#', 1)[1]:          # 'x.csv#grade=K|1|2&strand=mu': a course's slice
        want = dict(kv.split('=', 1) for kv in rel.split('#', 1)[1].split('&'))
        rd = list(csv.reader(io.StringIO(data.decode('utf-8-sig'))))
        idx = {k: rd[0].index(k) for k in want if rd and k in rd[0]}
        keep = [r for r in rd[1:] if len(idx) == len(want) and all(
            len(r) > idx[k] and r[idx[k]].strip() in v.split('|') for k, v in want.items())]
        out = io.StringIO()
        csv.writer(out, lineterminator='\n').writerows(([rd[0]] if rd else []) + keep)
        data = out.getvalue().encode('utf-8')
    elif '#' in rel:
        g = rel.split('#', 1)[1]
        rd = list(csv.reader(io.StringIO(data.decode('utf-8-sig'))))
        col = rd[0].index('grade') if rd and 'grade' in rd[0] else None
        out = io.StringIO()
        csv.writer(out, lineterminator='\n').writerows([rd[0]] + [r for r in rd[1:] if col is not None and len(r) > col
                                                                  and r[col].strip() == g] if rd else [])
        data = out.getvalue().encode('utf-8')
    return hashlib.sha256(data).hexdigest()[:16]


def stamps_dir():
    return STAMPS.parent / 'stamps.d'


def stamp_files():
    """Every file that holds stamp rows, in reading order: stamps.csv, then stamps.d/*.csv by name."""
    out = [STAMPS] if STAMPS.exists() else []
    d = stamps_dir()
    return out + (sorted(d.glob('*.csv')) if d.is_dir() else [])


def _read_file(path):
    with io.open(path, encoding='utf-8-sig', newline='') as f:
        return [{k: (r.get(k) or '') for k in COLS} for r in csv.DictReader(f)]


def _write_rows(new):
    """Record new rows: a new file in stamps.d/ when that folder exists, else appended to stamps.csv."""
    if not new:
        return None
    d = stamps_dir()
    if d.is_dir():
        import secrets
        name = '%s-%s.csv' % (dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ'), secrets.token_hex(3))
        path = d / name
        with io.open(path, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, COLS, lineterminator='\n')
            w.writeheader()
            w.writerows({k: r.get(k) or '' for k in COLS} for r in new)
        return path
    _migrate()
    fresh = not STAMPS.exists()
    with io.open(STAMPS, 'a', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLS, lineterminator='\n')
        if fresh:
            w.writeheader()
        w.writerows({k: r.get(k) or '' for k in COLS} for r in new)
    return STAMPS


def rows():
    out = []
    for p in stamp_files():
        out += _read_file(p)
    return out


_latest = None


def live_rows():
    """Every stamp row in order, less merge replays: a row that repeats an earlier one word for word after the node was
    read on other text (git's union merge of stamps.csv re-adds a branch's old rows after newer ones, 2026-12-10). A
    replay records nothing new, so it never counts as a node's latest or last full read."""
    out, first, hist = [], {}, {}
    for i, r in enumerate(rows()):
        k = tuple(r.get(c) or '' for c in COLS)
        h = hist.setdefault(r['node'], [])
        if k in first and any(j > first[k] and x != r['hashes'] for j, x in h):
            continue
        first.setdefault(k, i)
        h.append((i, r['hashes']))
        out.append(r)
    return out


def latest():
    global _latest, _by_key
    if _latest is None:
        _latest, _by_key = {}, None
        for r in live_rows():
            _latest[r['node']] = r
    return _latest


def prog_grades(subject):
    """Every grade value in a subject's progression files, in file order (K, 1, ... or L1, L2, ...)."""
    out = []
    for rel in files_of('prog:' + subject):
        f = _path(rel)
        if f.exists():
            with io.open(f, encoding='utf-8-sig', newline='') as fh:
                for r in csv.DictReader(fh):
                    g = (r.get('grade') or '').strip()
                    if g and g not in out:
                        out.append(g)
    return out


def prog_parts(subject):
    """The nodes a whole subject's progression is read in: its grades, or for arts and music its band and strand slices
    (backlog B8: the dashboard showed the whole file unread while all 20 slices were held)."""
    import chain
    if subject == chain.CHAIN['arts'] and chain.is_chain_subject(subject):
        return sorted({chain.prog_node(c) for c in chain.chain_courses() if chain._meta()[c]['subject'] == 'arts'})
    return ['prog:%s:%s' % (subject, g) for g in prog_grades(subject)]


def state(node):
    """'held' (a passing read, every file unchanged), 'changed' (a passing read, a file differs since), 'failed' (the
    latest read failed on the text that is there now) or 'bare' (never read, or changed since a failed read).
    A whole-subject progression node (prog:<subject>, no grade) also holds when every grade of it holds its own stamp
    (2026-12-01: per-grade and grade-band progression reads); it shows failed when any grade's read failed, else
    changed when any grade's stamp has moved."""
    r = latest().get(node)
    p = node.split(':')
    if p[0] == 'prog' and len(p) == 2 and (not r or _own_state(r) != 'held'):
        gs = [state(n) for n in prog_parts(p[1])]
        if gs and all(x == 'held' for x in gs):
            return 'held'
        if 'failed' in gs:
            return 'failed'
        if r:
            return _own_state(r)
        return 'changed' if 'changed' in gs else 'bare'
    s_ = _own_state(r) if r else 'bare'
    if p[0] == 'day' and s_ not in ('held', 'failed'):
        m = moved(node)
        if m:
            return 'held' if (m.get('result') or 'pass') == 'pass' else 'failed'
    return s_


def held_row(node):
    """The stamp row that makes a node held (its latest row, or for a moved day the read its text had), or None."""
    r = latest().get(node)
    if r and _own_state(r) == 'held':
        return r
    if node.startswith('day:') and (not r or _own_state(r) != 'failed'):
        m = moved(node)
        if m and (m.get('result') or 'pass') == 'pass':
            return m
    return None


def is_final(r):
    """A row recorded by a trusted final read (chain.py, "Trusted final reads")."""
    return bool(r) and (r.get('trust') or '') == 'final'


# ---- moved, not changed (2026-12-03, Lemay) ----------------------------------------------------------------------------
# A unit fix that inserts or cuts a day renumbers every later day: the file moves to a new name and its `day:` line
# changes, nothing else. A day whose text, the day number left out, matches the text a read saw (on any day of the same
# course) keeps that read: a pass stays green, a failure stays red. Any other change still waits for a re-read.
_DAYLINE = re.compile(rb'^day:[ \t]*\d+[ \t]*$', re.M)
_keys = {}


def day_key(rel):
    """A day file's hash with its `day: N` line blanked, line endings ignored; None for any other file."""
    if not re.fullmatch(r'courses/[^/]+/u[^/]+/d\d{3}\.md', rel):
        return None
    f = _path(rel)
    if not f.exists():
        return 'missing'
    data = f.read_bytes().replace(b'\r\n', b'\n')
    if (rel, data) not in _keys:
        _keys[(rel, data)] = hashlib.sha256(_DAYLINE.sub(b'day:', data, count=1)).hexdigest()[:16]
    return _keys[(rel, data)]


def _keys_of(files):
    ks = [day_key(f) for f in files]
    return '; '.join(ks) if ks and all(ks) and 'missing' not in ks else ''


_by_key = None


def moved(node):
    """The latest read of a day of this course whose text, the day number left out, is this day's text now: the
    record that read left, or None."""
    global _by_key
    if _by_key is None:
        _by_key = {}
        for n, r in latest().items():
            if n.startswith('day:') and r.get('keys'):
                _by_key.setdefault((n.split(':')[1], r['keys']), r)
    k = _keys_of(files_of(node))
    return _by_key.get((node.split(':')[1], k)) if k else None


def backfill_keys(write=False):
    """Fill `keys` on day rows whose files still have the hashes the read saw (so the key is of that same text).
    Returns how many rows it fills."""
    n = 0
    for path in stamp_files():
        rd, m = _read_file(path), 0
        for r in rd:
            if r['node'].startswith('day:') and not r.get('keys'):
                fs, hs = r['files'].split('; '), r['hashes'].split('; ')
                if len(fs) == len(hs) and all(file_hash(f) == h for f, h in zip(fs, hs)) and _keys_of(fs):
                    r['keys'] = _keys_of(fs)
                    m += 1
        n += m
        if write and m:
            with io.open(path, 'w', encoding='utf-8', newline='') as f:
                w = csv.DictWriter(f, COLS, lineterminator='\n')
                w.writeheader()
                for r in rd:
                    w.writerow({k: r.get(k) or '' for k in COLS})
    if write and n:
        _reset()
    return n


def _reset():
    global _latest, _by_key, _held
    _latest = _by_key = _held = None


def _own_state(r):
    fs, hs = r['files'].split('; '), r['hashes'].split('; ')
    same = all(file_hash(f) == h for f, h in zip(fs, hs)) and len(fs) == len(hs)
    if (r.get('result') or 'pass') == 'fail':
        return 'failed' if same else 'bare'
    return 'held' if same else 'changed'


SHOW = {'held': 'd', 'changed': 'c', 'failed': 'f', 'bare': 'w'}


# ---- work in flight (2026-12-02, Lemay: "the dashboard should show where all the work went") --------------------------
# A failed read is followed by a triage, a fix PR and a re-read. The Dashboard draws each step:
#   f  read failed, not triaged yet          t  read failed and triaged (findings sorted, fix to come)
#   p  a fix PR for it is open               r  a fix changed its text since the failed read: waiting for a re-read
# t, p and r refine f and the old "changed since a failed read" w; they are never a pass and never move the chain lock.
#   q  (a chain node, 2026-12-03) a contributor's own read passed: ready for the trusted final read, not green yet

_reports = _triage = _prs = None


def footer_reports():
    """{repo-relative path: (result, {node: {file: hash}})} for every runner report (read-hashes footer) under
    docs/reviews/. result is 'pass', 'fail' or None."""
    global _reports
    if _reports is None:
        import json
        _reports = {}
        for f in sorted((ROOT / 'docs' / 'reviews').rglob('*.md')):
            txt = f.read_text(encoding='utf-8-sig', errors='replace')
            m = re.search(r'<!-- read-hashes (\{.*\}) -->', txt)
            if not m:
                continue
            try:
                nodes = json.loads(m.group(1))
            except ValueError:
                continue
            head = txt.lstrip().replace('*', '').upper()
            res = 'pass' if head.startswith('STATUS: PASS') else 'fail' if head.startswith('STATUS: FAIL') else None
            _reports[f.relative_to(ROOT).as_posix()] = (res, nodes)
    return _reports


def _base(rel):
    """A report's own name, without the stamp-read- prefix accept() gives its filed copy."""
    b = rel.rsplit('/', 1)[-1]
    return b[len('stamp-read-'):] if b.startswith('stamp-read-') else b


def _first_added():
    """{repo-relative path: date the file first landed in git} for docs/reviews (today for a file not in git yet)."""
    out = {}
    try:
        log = subprocess.run(['git', 'log', '--diff-filter=A', '--name-only', '--format=@%cs', '--', 'docs/reviews'],
                             cwd=ROOT, capture_output=True, text=True, encoding='utf-8').stdout
    except OSError:
        return out
    day = ''
    for ln in log.splitlines():
        if ln.startswith('@'):
            day = ln[1:]
        elif ln:
            out[ln] = day                  # newest first, so the last date seen is the first add
    return out


def sweep(write=False):
    """Record every runner report under docs/reviews/ that says STATUS: FAIL and is not in stamps.csv yet, in place
    (no copy), dated by the day it landed in git. A pass still needs accept(): green stays a lead's call.
    Skips course-chain nodes (Arts and Music files its own reads), nodes whose files are gone, a read already on
    record with the same hashes, and a read older than the node's latest record. Returns the rows; write=True appends
    them to stamps.csv."""
    import chain
    have = rows()
    seen = {(r['node'], r['report']) for r in have} | {(r['node'], _base(r['report'])) for r in have}
    same = {(r['node'], r['hashes'], r.get('result') or 'pass') for r in have}
    last, latest = {}, {}
    for r in have:
        last[r['node']] = max(last.get(r['node'], ''), r.get('date') or '')
        latest[r['node']] = r
    dates, today = _first_added(), dt.date.today().isoformat()
    order = {'g': 0, 'p': 1, 'r': 2, 'v': 3}

    def key(rel):
        b = _base(rel)
        m = re.match(r'([a-z]*)(\d*)', b)
        return (dates.get(rel, today), order.get(m.group(1), 4), int(m.group(2) or 0), b)
    new = []
    for rel in sorted(footer_reports(), key=key):
        res, nodes = footer_reports()[rel]
        if res != 'fail':
            continue
        day = dates.get(rel, today)
        for n, fh in nodes.items():
            fs, hs = list(fh), list(fh.values())
            if (n, rel) in seen or (n, _base(rel)) in seen or (n, '; '.join(hs), 'fail') in same:
                continue
            if chain.in_chain(n) or last.get(n, '') > day or not all(_path(f).exists() for f in fs):
                continue
            if n in latest and (latest[n].get('result') or 'pass') == 'pass' and latest[n]['hashes'] != '; '.join(hs) and \
                    latest[n]['hashes'].split('; ') == [file_hash(f) for f in latest[n]['files'].split('; ')]:
                continue   # an earlier round on text since replaced: the node's latest read passed on the text now
            new.append(dict(node=n, files='; '.join(fs), hashes='; '.join(hs), date=day, report=rel,
                            reader='Codex night read' if '/codex-night-' in rel else 'runner read', result='fail',
                            kind='', anchor='', parents='',
                            keys=_keys_of(fs) if all(file_hash(x) == h for x, h in zip(fs, hs)) else '', trust=''))
            last[n] = day
    if write and new:
        _write_rows(new)
        global _latest
        _latest = None
    return new


def triage():
    """{report name: (repo-relative triage path, finding count)} from the triage reports (docs/reviews/**/triage/)."""
    global _triage
    if _triage is None:
        _triage = {}
        for f in sorted((ROOT / 'docs' / 'reviews').rglob('triage/*.md')):
            txt = f.read_text(encoding='utf-8-sig', errors='replace')
            m = re.search(r'^Source:\s*(\S+)', txt, re.M)
            if not m:
                continue
            c = re.search(r'^Counts:(.*)$', txt, re.M)
            n = sum(int(x) for x in re.findall(r'\d+', c.group(1))) if c else 0
            _triage[re.split(r'[\\/]', m.group(1).strip())[-1]] = (f.relative_to(ROOT).as_posix(), n)
    return _triage


def open_prs():
    """{node: (number, url)} for the open fix PRs listed in the JSON file $CURIO_OPEN_PRS (CI writes it from the GitHub
    API: a list of {number, url, head, body}). A PR names its nodes in a <!-- nodes: a, b --> line, or is matched by
    its branch lead/fix-<source> to the read report <prefix>-<source>.md."""
    global _prs
    if _prs is None:
        import json
        _prs = {}
        p = os.environ.get('CURIO_OPEN_PRS')
        if not p or not os.path.exists(p):
            return _prs
        prs = json.load(io.open(p, encoding='utf-8'))
        by_src = {}
        for rel, (res, nodes) in footer_reports().items():
            m = re.match(r'[a-z]+\d+-(.+)\.md$', _base(rel))
            if m:
                by_src.setdefault(m.group(1), set()).update(nodes)
        for pr in prs:
            ns = set()
            m = re.search(r'<!-- nodes: (.*?) -->', pr.get('body') or '')
            if m:
                ns |= {x.strip() for x in m.group(1).split(',') if x.strip()}
            h = pr.get('head') or ''
            if h.startswith('lead/fix-'):
                ns |= by_src.get(h[len('lead/fix-'):], set())
            for n in ns:
                _prs.setdefault(n, (pr['number'], pr['url']))
    return _prs


def work(node):
    """The work letter for a node that is not green: 'f', 't', 'p' or 'r' while a failed read is the latest record,
    None otherwise (the node keeps its stamp state's letter)."""
    r = latest().get(node)
    if node.startswith('day:') and (not r or _own_state(r) not in ('held', 'failed')) and moved(node):
        r = moved(node)                       # moved, not changed: the read its text had
        if (r.get('result') or 'pass') == 'pass':
            return None
        return 'p' if node in open_prs() else 't' if _base(r['report']) in triage() else 'f'
    if r and (r.get('result') or 'pass') == 'fail':
        if node in open_prs():
            return 'p'
        if _own_state(r) == 'bare':
            return 'r'
        return 't' if _base(r['report']) in triage() else 'f'
    p = node.split(':')
    if p[0] == 'prog' and len(p) == 2:       # a whole subject: its most urgent grade
        ls = [work(n) for n in prog_parts(p[1])]
        return next((x for x in 'ftpr' if x in ls), None)
    return None


def work_info(node):
    """For the Dashboard bubble: [read report, triage (path, findings), (PR number, url)], or None."""
    r = latest().get(node)
    if not r or (r.get('result') or 'pass') != 'fail':
        return None
    return [r['report'], triage().get(_base(r['report'])), open_prs().get(node)]


def _letter(node):
    s = state(node)
    if s in ('failed', 'bare'):
        return work(node) or SHOW[s]
    if s == 'held' and _chain_node(node) and not is_final(held_row(node)):
        # a contributor's read passed: ready for the trusted final read (q), or held (h) while the course chain keeps
        # its layer queued behind the grade below or blocked under a layer above (2026-12-10, Lemay: the board shows
        # the real stage of queued work)
        return 'h' if node in held() else 'q'
    return SHOW[s]


_held = None


def held():
    """{node: why} for every chain node whose layer chain.issue_layers() holds (queued or blocked): the reason names
    the courses below that have not finished the layer, or the layer above that is not green."""
    global _held
    if _held is None:
        import chain
        _held, cache = {}, {}
        for c in chain.chain_courses():
            ln = chain.issue_layers(c, cache)
            for i, (k, title, st, ns) in enumerate(ln):
                if st == 'queued':
                    below = sorted((x for x in chain.chain_courses() if chain.family(x) == chain.family(c)
                                    and chain.grade_rank(x) < chain.grade_rank(c)), key=chain.grade_rank)
                    wait = [x for x in below if any(r[2] not in ('green', 'final read') for r in cache[x][:i + 1])]
                    why = 'Waits for %s to finish its %s first (grades go up one at a time).' % (', '.join(
                        chain._meta()[x]['title'] for x in wait), title.lower())
                elif st == 'blocked':
                    up = next((t for _, t, s2, _ in reversed(ln[:i]) if s2 != 'green'), 'the layer above')
                    why = 'Waits for this course\'s %s to turn green.' % up.lower()
                else:
                    continue
                for n, _, _ in ns:
                    _held[n] = why
    return _held


def _chain_node(node):
    import chain
    return chain.in_chain(node)


def shown(node, s_):
    """The plan-flow state to draw for a node whose hand state is s_ ('d' done, 'a', 'e', '.'). Off STRICT, s_ unchanged.
    On STRICT, a node with a read on record shows that read's state whatever its hand state (2026-12-02: a read is the
    truth, so a stamped frame or day in any subject shows, not only one the lead marked done); a node marked done with
    no read on record waits for one (w)."""
    if not STRICT or node.split(':')[0] not in LAYERS + ('section',):
        return s_
    if _on_record(node):
        return _letter(node)
    return 'w' if s_ == 'd' else s_


def _on_record(node):
    if node in latest() or (node.startswith('day:') and moved(node)):
        return True
    p = node.split(':')
    return p[0] == 'prog' and len(p) == 2 and any(n in latest() for n in prog_parts(p[1]))


def day_shown(course, day, written, closed):
    """A written day's cell: off STRICT, done when its grade has a close report (the old rule); on, done only with a
    holding stamp of its own, else changed since its read (c) or waiting for one (w)."""
    if not written:
        return None
    if not STRICT:
        return 'd' if closed else 'a'
    return _letter('day:%s:%d' % (course, day))


def _migrate():
    """Give an older stamps.csv the current header (new columns empty on old rows)."""
    if not STAMPS.exists():
        return
    with io.open(STAMPS, encoding='utf-8', newline='') as f:
        rd = list(csv.DictReader(f))
        head = f.seek(0) or f.readline().strip().split(',')
    if head == COLS:
        return
    with io.open(STAMPS, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLS, lineterminator='\n')
        w.writeheader()
        for r in rd:
            w.writerow({k: r.get(k) or '' for k in COLS})


def add(node, report, reader, files=None, date=None, hashes=None, result='pass', kind='full', ripple=True, trust=''):
    if not report.startswith('docs/reviews/') or not (ROOT / report).exists():
        sys.exit('stamp: the report must be a file under docs/reviews/: %s' % report)
    if not reader.strip():
        sys.exit('stamp: name the reader')
    fs = list(files) if files else files_of(node)
    if not fs:
        sys.exit('stamp: no files for %s; pass --files' % node)
    missing = [f for f in fs if not _path(f).exists()]
    if missing:
        sys.exit('stamp: missing: %s' % ', '.join(missing))
    hs = list(hashes or [file_hash(x) for x in fs])
    anchor = parents = ''
    import chain
    if chain.in_chain(node):
        anchor, parents = chain.anchor_for(node, fs, hs, result, kind, ripple)
    elif result == 'pass' and chain.tracked(node):   # outside the chains: the parent text read against, for delta reads
        parents = chain.parent_record(node)
    _write_rows([dict(node=node, files='; '.join(fs), hashes='; '.join(hs),
                      date=date or dt.date.today().isoformat(), report=report, reader=reader, result=result,
                      kind=kind if kind != 'full' else '', anchor=anchor, parents=parents,
                      keys=_keys_of(fs) if all(file_hash(x) == h for x, h in zip(fs, hs)) else '', trust=trust)])
    global _latest
    _latest = None
    return state(node)


def done_nodes():
    """flow-status.csv nodes of the stamped layers whose row says done."""
    p = ROOT / 'data' / 'plans' / 'flow-status.csv'
    out = []
    with io.open(p, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            if r['state'] == 'done' and r['node'].split(':')[0] in LAYERS:
                out.append(r['node'])
    return out


def green_days():
    """(course, day) for every written day that is green today: its grade has a sample report (plan_flow's rule)."""
    out = []
    for d in sorted(glob.glob(str(ROOT / 'courses' / '*'))):
        c = Path(d).name
        closed = glob.glob(str(ROOT / 'docs' / 'reviews' / c / ('ladder-sample-%s-a-*.md' % c))) + \
            glob.glob(str(ROOT / 'docs' / 'reviews' / ('ladder-sample-%s-a-*.md' % c)))
        if not closed:
            continue
        for f in glob.glob(os.path.join(d, 'u*', 'd[0-9][0-9][0-9].md')):
            out.append((c, int(Path(f).name[1:4])))
    return sorted(set(out))


def would_flip():
    """Per layer: how many green cells STRICT would turn, and the first few."""
    by = {}
    for n in done_nodes():
        if state(n) != 'held':
            by.setdefault(n.split(':')[0], []).append(n)
    for c, d in green_days():
        n = 'day:%s:%d' % (c, d)
        if state(n) != 'held':
            by.setdefault('day', []).append(n)
    return by


GOLIVE = ('science-kindergarten', 'science-grade-1', 'science-grade-2', 'science-grade-3')   # live first (2026-11-30)
DAYS_A_LINE = 5


def _grade(g):
    g = (g or '').strip()
    if g.upper() == 'K':
        return 0
    m = re.search(r'\d+', g)
    return int(m.group()) if m else 99


def queue():
    """Read-queue lines for every cell would_flip() lists, in go-live order: science K to 3, then the other closed K to 3
    courses (social studies, ELA), then the other core courses by grade, then the rest. Within a course: its
    progression grade, its frame and scope and sequence, each unit plan, then its days, DAYS_A_LINE at a time within one
    section folder. Line kinds (the Codex runner's plan-reads mode reads them):
        prog <subject> <grade>      data/progressions/<subject>.csv, that grade's rows       stamps prog:<subject>:<grade>
        prog <subject> K,1,2        a band of grades (written by hand, not by queue())       stamps each grade's node
        scope <course>              frame.md and scope-and-sequence.md                       stamps frame:, ss:
        unit <course> <n>           unit plan sNN.md (its section plans read for context)    stamps unit:<course>:<n>
        days <course> <a>-<b>       those day files                                          stamps day:<course>:<d> each
    Returns (lines, skipped): skipped are nodes with no file to read."""
    with io.open(ROOT / 'data' / 'plans' / 'course-list.csv', encoding='utf-8', newline='') as f:
        meta = {r['id']: r for r in csv.DictReader(f)}
    by = would_flip()
    skipped, work = [], {}
    import chain
    for k in LAYERS:
        for n in by.get(k, []):
            if chain.in_chain(n) or (k == 'prog' and chain.is_chain_subject(n.split(':')[1])):
                continue                      # chain courses read top down: `chain.py queue` makes their lines
            fs = files_of(n)
            if not fs or not all(_path(x).exists() for x in fs):
                skipped.append(n)
                continue
            p = n.split(':')
            if k == 'prog':
                c = next((i for i, r in meta.items() if len(p) > 2 and r['grade'] == p[2] and r.get('core') == 'yes'
                          and r['subject'].replace('ela', 'english-language-arts') == p[1]), 'zz-prog-' + p[1])
                work.setdefault(c, {}).setdefault('prog', []).append('prog %s %s' % (p[1], p[2] if len(p) > 2 else 'all'))
            elif k in ('frame', 'ss'):
                work.setdefault(p[1], {}).setdefault('scope', set()).add('scope %s' % p[1])
            elif k == 'unit':
                work.setdefault(p[1], {}).setdefault('unit', []).append('unit %s %s' % (p[1], p[2]))
            else:
                work.setdefault(p[1], {}).setdefault('day', []).append((fs[0].split('/')[2], int(p[2])))

    def rank(c):
        r = meta.get(c, {})
        g = _grade(r.get('grade'))
        if c in GOLIVE:
            return (0, GOLIVE.index(c), c)
        if r.get('core') == 'yes' and g <= 3 and r.get('subject') in ('social-studies', 'ela'):
            return (1, g, c)
        return (2 if r.get('core') == 'yes' else 3, g, c)
    lines = []
    for c in sorted(work, key=rank):
        w = work[c]
        lines += w.get('prog', []) + sorted(w.get('scope', ()))
        lines += sorted(w.get('unit', []), key=lambda x: int(x.split()[-1]))
        run = []
        for sec, d in sorted(w.get('day', []), key=lambda x: x[1]) + [(None, 0)]:
            if run and (sec != run[0][0] or len(run) == DAYS_A_LINE or d != run[-1][1] + 1):
                lines.append('days %s %d-%d' % (c, run[0][1], run[-1][1]))
                run = []
            if sec:
                run.append((sec, d))
    return lines, skipped


def line_nodes(line):
    """The nodes one queue line covers (see queue() for the kinds), and a short description for the reader."""
    p = line.split()
    if p[0] == 'prog' and len(p) == 3 and p[2] == 'all':
        return ['prog:%s' % p[1]], 'the %s progression, every row' % p[1]
    if p[0] == 'delta' and len(p) == 2:          # a course chain's small-change read (scripts/chain.py)
        return [p[1]], 'a small-change read of %s' % p[1]
    if p[0] == 'prog' and len(p) == 4:           # one chain course's slice: prog <subject> K,1,2 <strand>
        import chain
        return ['prog:%s:%s:%s' % (p[1], chain.band_of(p[2].split(',')), p[3])], \
            'the %s progression, grade %s rows of strand %s' % (p[1], p[2].replace(',', ', '), p[3])
    if p[0] == 'prog' and len(p) == 3:           # one grade, or a band "K,1,2": each grade stamps its own node
        import chain
        gs = p[2].split(',')                     # a chain subject's band also stamps each course slice in it
        return ['prog:%s:%s' % (p[1], g) for g in gs] + chain.slices_for_band(p[1], gs), \
            'the %s progression, grade %s rows' % (p[1], ', '.join(gs))
    if p[0] == 'section' and len(p) == 3:
        return ['section:%s:%s' % (p[1], p[2])], 'section %s plan and its pieces, %s' % (p[2], p[1])
    if p[0] == 'frame' and len(p) == 2:          # the frame alone (a course frame read, 2026-12-03)
        return ['frame:' + p[1]], 'the course frame of %s' % p[1]
    if p[0] == 'scope' and len(p) == 2:
        return [n for n in ('frame:' + p[1], 'ss:' + p[1]) if all(_path(f).exists() for f in files_of(n))], \
            'the course frame and scope and sequence of %s' % p[1]
    if p[0] == 'unit' and len(p) == 3 and p[2].isdigit():
        return ['unit:%s:%d' % (p[1], int(p[2]))], 'unit %s plan of %s' % (p[2], p[1])
    m = re.fullmatch(r'(\d+)-(\d+)', p[2]) if p[0] == 'days' and len(p) == 3 else None
    if m:
        return ['day:%s:%d' % (p[1], d) for d in range(int(m.group(1)), int(m.group(2)) + 1)], \
            'days %s of %s' % (p[2], p[1])
    sys.exit('stamp: not a queue line: %s' % line)


def line_info(line):
    if line.split()[0] == 'delta':
        import chain
        return chain.delta_info(line.split()[1])
    nodes, what = line_nodes(line)
    out = {}
    for n in nodes:
        fs = files_of(n)
        if not fs or not all(_path(f).exists() for f in fs):
            sys.exit('stamp: no file to read for %s' % n)
        out[n] = {f: file_hash(f) for f in fs}
    return {'nodes': out, 'what': what}


def accept(report, reader, date=None, final=False):
    """File a runner report (with its read-hashes footer) under docs/reviews/<course>/ and record every node it covers
    against the hashes the read saw. STATUS: PASS stamps them green, and only if every file still has that hash;
    STATUS: FAIL records the failure, so the node shows red until its text changes (then it waits for a re-read).
    Returns the filed path."""
    import json
    import shutil
    txt = io.open(report, encoding='utf-8-sig').read()
    head = txt.lstrip().replace('*', '').upper()
    result = 'pass' if head.startswith('STATUS: PASS') else 'fail' if head.startswith('STATUS: FAIL') else None
    if not result:
        sys.exit('stamp: neither STATUS: PASS nor STATUS: FAIL: %s' % report)
    m = re.search(r'<!-- read-hashes (\{.*\}) -->', txt)
    if not m:
        sys.exit('stamp: no read-hashes footer (not a runner report): %s' % report)
    nodes = json.loads(m.group(1))
    kind = 'delta' if re.search(r'<!-- read-kind delta -->', txt) else 'full'
    rip = re.search(r'^\W*RIPPLE:\W*(\w+)', txt, re.M | re.I)
    if kind == 'delta' and result == 'pass' and not rip:
        sys.exit('stamp: a small-change read must say RIPPLE: none or RIPPLE: yes: %s' % report)
    ripple = kind != 'delta' or rip.group(1).lower() != 'none'
    moved = ['%s %s' % (f, n) for n, fh in nodes.items() for f, h in fh.items() if file_hash(f) != h]
    if moved and result == 'pass':
        sys.exit('stamp: changed since the read, read again: %s' % '; '.join(moved))
    first = next(iter(nodes))
    course = first.split(':')[1]
    sub = course if first.split(':')[0] != 'prog' else 'progressions'
    if final:
        import chain
        chain.final_ready(nodes)              # a final read follows a contributor's own passing read of the same text
    if kind == 'delta':
        import chain
        chain.delta_ready(first)              # refuses a read whose node has since drifted past the cap
    if sub != 'progressions' and 'late leans' not in txt.lower():
        try:                                  # Lemay 2026-12-07: these courses' reads take up their late leans
            import school_year
            if school_year.read_pack(course):
                print('stamp: note: %s has flagged late leans (school_year.py pack %s) and this report has no '
                      '"Late leans" section' % (course, course))
        except Exception:
            pass
    dest = ROOT / 'docs' / 'reviews' / sub / ('stamp-read-%s' % Path(report).name)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(report, dest)
    rel = dest.relative_to(ROOT).as_posix()
    for n, fh in nodes.items():
        add(n, rel, reader, files=list(fh), date=date, hashes=list(fh.values()), result=result, kind=kind,
            ripple=ripple, trust='final' if final else '')
    return rel


def self_test():
    import tempfile
    global ROOT, STAMPS, _latest
    keep = ROOT, STAMPS
    with tempfile.TemporaryDirectory() as t:
        ROOT = Path(t)
        STAMPS = ROOT / 'data' / 'plans' / 'stamps.csv'
        (ROOT / 'data' / 'plans').mkdir(parents=True)
        (ROOT / 'docs' / 'courses' / 'demo').mkdir(parents=True)
        (ROOT / 'docs' / 'reviews').mkdir(parents=True)
        (ROOT / 'docs' / 'reviews' / 'r.md').write_text('ok\n', encoding='utf-8')
        f = ROOT / 'docs' / 'courses' / 'demo' / 's01.md'
        f.write_text('plan\n', encoding='utf-8')
        _latest = None
        assert state('unit:demo:1') == 'bare'
        assert add('unit:demo:1', 'docs/reviews/r.md', 'tester') == 'held'
        f.write_text('plan, edited\n', encoding='utf-8')
        _latest = None
        assert state('unit:demo:1') == 'changed'
        f.write_bytes(b'plan\r\n')                       # a line-ending change alone is not an edit
        assert state('unit:demo:1') == 'held'
        pr = ROOT / 'data' / 'progressions'
        pr.mkdir(parents=True)
        (pr / 'demo.csv').write_text('grade,skill\nK,a\n1,b\n', encoding='utf-8')
        assert files_of('prog:demo:K') == ['data/progressions/demo.csv#K']
        assert add('prog:demo:K', 'docs/reviews/r.md', 'tester') == 'held'
        (pr / 'demo.csv').write_text('grade,skill\nK,a\n1,b changed\n', encoding='utf-8')
        _latest = None
        assert state('prog:demo:K') == 'held'            # another grade's row changed
        (pr / 'demo.csv').write_text('grade,skill\nK,a changed\n1,b changed\n', encoding='utf-8')
        assert state('prog:demo:K') == 'changed'
        _latest = None
        assert state('prog:demo') == 'changed'           # a whole node shows a moved grade stamp
        info = line_info('prog demo K,1')
        assert sorted(info['nodes']) == ['prog:demo:1', 'prog:demo:K']
        add('prog:demo:K', 'docs/reviews/r.md', 'tester')
        assert state('prog:demo') == 'bare'              # K holds, grade 1 still waits for its read
        add('prog:demo:1', 'docs/reviews/r.md', 'tester')
        assert state('prog:demo') == 'held'              # every grade holds its own stamp
        (pr / 'demo.csv').write_text('grade,skill\nK,a changed\n1,b changed again\n', encoding='utf-8')
        _latest = None
        assert state('prog:demo') == 'changed'
        global STRICT
        was = STRICT
        STRICT = True
        assert shown('unit:demo:1', 'd') == 'd' and shown('unit:demo:2', 'd') == 'w' and shown('unit:demo:2', 'a') == 'a'
        f.write_text('plan, edited again\n', encoding='utf-8')
        assert shown('unit:demo:1', 'd') == 'c'
        STRICT = False
        assert shown('unit:demo:2', 'd') == 'd'
        STRICT = was
        info = line_info('unit demo 1')
        assert list(info['nodes']) == ['unit:demo:1']
        rep = ROOT / 'rep.md'
        rep.write_text('STATUS: PASS\nok\n<!-- read-hashes %s -->\n' % __import__('json').dumps(info['nodes']), encoding='utf-8')
        assert accept(str(rep), 'tester').startswith('docs/reviews/demo/') and state('unit:demo:1') == 'held'
        f.write_text('plan, edited a third time\n', encoding='utf-8')
        try:
            accept(str(rep), 'tester')
            raise AssertionError('accepted a report whose file changed')
        except SystemExit:
            pass
        info = line_info('unit demo 1')
        rep.write_text('STATUS: FAIL\nbad\n<!-- read-hashes %s -->\n' % __import__('json').dumps(info['nodes']), encoding='utf-8')
        accept(str(rep), 'tester')
        assert state('unit:demo:1') == 'failed' and day_shown('demo', 1, True, True) == 'w'
        global _reports, _triage, _prs
        _reports = _triage = _prs = None
        was2, STRICT = STRICT, True
        assert shown('unit:demo:1', 'd') == 'f'
        tri = ROOT / 'docs' / 'reviews' / 'night' / 'triage'
        tri.mkdir(parents=True)
        (tri / 't1-triage-rep.md').write_text('STATUS: DONE\nSource: x\\rep.md\nCounts: align 2, owner 1.\n', encoding='utf-8')
        _triage = None
        assert shown('unit:demo:1', 'd') == 't' and work_info('unit:demo:1')[1][1] == 3
        prs = ROOT / 'prs.json'
        prs.write_text('[{"number": 7, "url": "u", "head": "x", "body": "<!-- nodes: unit:demo:1 -->"}]', encoding='utf-8')
        os.environ['CURIO_OPEN_PRS'], _prs = str(prs), None
        assert shown('unit:demo:1', 'd') == 'p'
        del os.environ['CURIO_OPEN_PRS']
        _prs = None
        f.write_text('plan, fixed\n', encoding='utf-8')
        assert state('unit:demo:1') == 'bare'           # changed since the failed read: waiting for a re-read
        assert shown('unit:demo:1', 'd') == 'r' and shown('unit:demo:2', 'd') == 'w'
        # sweep: a failed runner report committed under docs/reviews/ but never accepted is recorded in place
        (ROOT / 'docs' / 'courses' / 'demo' / 's02.md').write_text('plan 2\n', encoding='utf-8')
        info = line_info('unit demo 2')
        (ROOT / 'docs' / 'reviews' / 'night' / 'v1-unit-demo-2.md').write_text(
            'STATUS: FAIL\nbad\n<!-- read-hashes %s -->\n' % __import__('json').dumps(info['nodes']), encoding='utf-8')
        _reports = None
        got = sweep(write=True)
        assert [r['node'] for r in got] == ['unit:demo:2'] and shown('unit:demo:2', 'd') == 'f' and sweep() == []
        # a round 1 FAIL left uncommitted to stamps.csv, then fixed and passed: the pass on today's text stands
        (ROOT / 'docs' / 'courses' / 'demo' / 's03.md').write_text('plan 3\n', encoding='utf-8')
        (ROOT / 'docs' / 'reviews' / 'night' / 'v1-unit-demo-3.md').write_text(
            'STATUS: FAIL\nbad\n<!-- read-hashes %s -->\n' % __import__('json').dumps(line_info('unit demo 3')['nodes']),
            encoding='utf-8')
        (ROOT / 'docs' / 'courses' / 'demo' / 's03.md').write_text('plan 3, fixed\n', encoding='utf-8')
        add('unit:demo:3', 'docs/reviews/r.md', 'tester')
        _reports = None
        assert sweep() == [] and state('unit:demo:3') != 'failed'
        # moved, not changed: a day inserted before days 1 and 2 renumbers them; their reads move with their text
        dd = ROOT / 'courses' / 'demo' / 'u01'
        dd.mkdir(parents=True)
        (dd / 'd001.md').write_text('---\nday: 1\n---\nsing\n', encoding='utf-8')
        (dd / 'd002.md').write_text('---\nday: 2\n---\nclap\n', encoding='utf-8')
        add('day:demo:1', 'docs/reviews/r.md', 'tester')
        add('day:demo:2', 'docs/reviews/r.md', 'tester', result='fail')
        (dd / 'd003.md').write_text('---\nday: 3\n---\nclap\n', encoding='utf-8')
        (dd / 'd002.md').write_text('---\nday: 2\n---\nsing\n', encoding='utf-8')
        (dd / 'd001.md').write_text('---\nday: 1\n---\nnew day\n', encoding='utf-8')
        _reset()
        assert state('day:demo:2') == 'held' and state('day:demo:3') == 'failed' and state('day:demo:1') == 'changed'  # its old read is of other text
        assert shown('day:demo:2', 'a') == 'd' and shown('day:demo:3', 'a') == 'f'
        (dd / 'd002.md').write_text('---\nday: 2\n---\nsing louder\n', encoding='utf-8')
        assert state('day:demo:2') == 'bare' and not moved('day:demo:2')   # moved and edited: waits for a re-read
        # stamps.d (2026-12-10): with the folder present a record goes to its own file; stamps.csv is left as it was
        n0 = len(rows())
        before = STAMPS.read_text(encoding='utf-8')
        stamps_dir().mkdir()
        add('unit:demo:3', 'docs/reviews/r.md', 'tester', result='fail')
        _reset()
        assert STAMPS.read_text(encoding='utf-8') == before and len(list(stamps_dir().glob('*.csv'))) == 1
        assert len(rows()) == n0 + 1 and state('unit:demo:3') == 'failed'   # the newer file's row is the latest
        add('unit:demo:3', 'docs/reviews/r.md', 'tester')
        _reset()
        assert len(list(stamps_dir().glob('*.csv'))) == 2 and state('unit:demo:3') == 'held'
        # a merge replay of an old row (other text) after the newer read does not become the latest row
        old_row = dict(latest()['unit:demo:3'])
        (ROOT / 'docs' / 'courses' / 'demo' / 's03.md').write_text('plan 3, fixed twice\n', encoding='utf-8')
        add('unit:demo:3', 'docs/reviews/r.md', 'tester')
        _write_rows([old_row])
        _reset()
        assert state('unit:demo:3') == 'held'
        STRICT = was2
    ROOT, STAMPS = keep
    _latest = _reports = _triage = _prs = None
    print('stamp self-test: ok')


def main(a):
    if a == ['--self-test']:
        return self_test()
    ap = argparse.ArgumentParser(prog='stamp.py')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('add')
    p.add_argument('node')
    p.add_argument('--report', required=True)
    p.add_argument('--reader', required=True)
    p.add_argument('--files', nargs='*')
    p = sub.add_parser('check')
    p.add_argument('nodes', nargs='+')
    p = sub.add_parser('status')
    p.add_argument('--layer', choices=LAYERS)
    sub.add_parser('would-flip')
    p = sub.add_parser('line')
    p.add_argument('text')
    p = sub.add_parser('accept')
    p.add_argument('report')
    p.add_argument('--reader', required=True)
    p.add_argument('--final', action='store_true',
                   help='a trusted final read of chain nodes (only a trusted commit may add it: chain.py trust)')
    p = sub.add_parser('sweep', help='record failed runner reports not in stamps.csv yet (dry run without --write)')
    p.add_argument('--write', action='store_true')
    p = sub.add_parser('keys', help='fill the moved-not-changed keys on day rows that still hold (dry run without --write)')
    p.add_argument('--write', action='store_true')
    p = sub.add_parser('queue')
    p.add_argument('--out', help='write the lines to this file instead of printing them')
    o = ap.parse_args(a)
    if o.cmd == 'add':
        print('%s: %s' % (o.node, add(o.node, o.report, o.reader, o.files)))
    elif o.cmd == 'check':
        for n in o.nodes:
            print('%s: %s' % (n, state(n)))
    elif o.cmd == 'status':
        for n in done_nodes():
            if not o.layer or n.startswith(o.layer + ':'):
                print('%-60s %s' % (n, state(n)))
    elif o.cmd == 'line':
        import json
        print(json.dumps(line_info(o.text), sort_keys=True))
    elif o.cmd == 'accept':
        print('filed and recorded: %s' % accept(o.report, o.reader, final=o.final))
    elif o.cmd == 'sweep':
        new = sweep(o.write)
        for r in new:
            print('%s  %s  %s' % (r['date'], r['node'], r['report']))
        print('%d failed reads %s' % (len(new), 'recorded' if o.write else 'to record (dry run)'), file=sys.stderr)
    elif o.cmd == 'keys':
        print('%d day rows %s' % (backfill_keys(o.write), 'filled' if o.write else 'to fill (dry run)'))
    elif o.cmd == 'queue':
        lines, skipped = queue()
        if o.out:
            io.open(o.out, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
        else:
            print('\n'.join(lines))
        print('%d lines; %d nodes with no file to read: %s' % (len(lines), len(skipped), ', '.join(skipped)),
              file=sys.stderr)
    else:
        by = would_flip()
        total = sum(len(v) for v in by.values())
        print('STRICT is %s. Green cells that would show off green with it on: %d' % ('on' if STRICT else 'off', total))
        for k in LAYERS:
            v = by.get(k, [])
            print('  %-6s %5d  %s' % (k, len(v), ', '.join(v[:4]) + (' ...' if len(v) > 4 else '')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]) or 0)
