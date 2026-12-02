r"""Course chain: each course of a chain subject is a tree of layers, and only work whose layers above are all green may
change (Lemay, 2026-12-02; the test runs on Arts and Music only).

    python -X utf8 scripts/chain.py status [<course>] [--all]    the tree: every node's own stamp state and chain state
    python -X utf8 scripts/chain.py queue                        the next read line for every workable node
    python -X utf8 scripts/chain.py regreen <node> [--dry-run]   a spelling or punctuation edit turns a node green again
    python -X utf8 scripts/chain.py lock --base <sha>            fail when a change reaches below a layer that is not green
    python -X utf8 scripts/chain.py issues [--apply]             mirror the tree on GitHub issues (the chain workflow)
    python -X utf8 scripts/chain.py --self-test

The tree of one course (`tree()`): its progression slice (prog:<subject>:<band>:<strand>, the course's rows of the
subject's progression) -> frame -> scope and sequence (scope-and-sequence.md and days.csv) -> each unit plan (sNN.md)
-> each section (section:<course>:<n.m>: the section plan uNN-M.md and the pieces in its folder) -> each day. Course
check days (stretch C) hang from the scope and sequence.

Green in the chain: a node's own stamp holds (scripts/stamp.py) and its parent is green and has not moved since this
node was read. Each stamp row of a chain node records an anchor (the text its children were read against) and its
parent's anchor at the time of the read. A full read moves the anchor. A mechanical re-green (`regreen`: spelling,
punctuation, case, generated tables) and a small-change read that finds no ripple (`delta <node>`, RIPPLE: none) keep
it, so the nodes below stay green. A small-change read with RIPPLE: yes moves it, so the children need a read.

The lock: a node may change only while every node above it is green (on the base commit). The gate runs `lock` on
every pull request and every push to main; the label `chain-override` on a pull request (the owner's call, for a
safety fix) turns a failure into a report. Paths outside a chain course never fail it. The reader's name in a stamp
is information only: nothing checks that the reader is not the writer (Lemay, 2026-12-02).
"""
import argparse
import csv
import contextlib
import difflib
import glob
import io
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import stamp  # noqa: E402

CHAIN = {'arts': 'arts-and-music'}    # course-list subject -> plan-flow subject slug (stamp.PROG_FILES)
LAYER_NAMES = (('prog', 'Progression'), ('frame', 'Course frame'), ('ss', 'Scope and sequence'),
               ('unit', 'Unit plans'), ('section', 'Sections'), ('day', 'Days'))
DRIFT_CAP = 0.15     # a small-change read covers at most this share of changed words since the last full read
MECH_CAP = 20        # a mechanical re-green changes at most this many words
NEGATIONS = {'not', 'no', 'never', 'none', 'nor', 'cannot', 'can', 'cant', 'dont', 'do', 'does', 'doesnt', 'must',
             'should', 'may', 'might', 'always', 'only', 'without', 'all', 'any', 'some', 'more', 'less', 'most',
             'least', 'before', 'after', 'above', 'below', 'yes', 'add', 'odd', 'even'}


# ---------------------------------------------------------------- which courses, and their trees

_metas = {}


def _meta():
    k = str(stamp.ROOT)
    if k not in _metas:
        with io.open(stamp.ROOT / 'data' / 'plans' / 'course-list.csv', encoding='utf-8', newline='') as f:
            _metas[k] = {r['id']: r for r in csv.DictReader(f)}
    return _metas[k]


def chain_courses():
    return [c for c, r in _meta().items() if r['subject'] in CHAIN and r.get('status', 'active') == 'active']


def is_chain(course):
    r = _meta().get(course)
    return bool(r and r['subject'] in CHAIN)


def is_chain_subject(slug):
    return slug in CHAIN.values()


def in_chain(node):
    p = node.split(':')
    if p[0] == 'prog':
        return len(p) == 4 and is_chain_subject(p[1])
    return len(p) >= 2 and is_chain(p[1])


def _course_filter(course):
    """('K-2', ['K', '1', '2'], 'mu') from the course list's rows column (grade:K|1|2&strand:mu)."""
    r = _meta()[course]
    want = dict(kv.split(':', 1) for kv in r['rows'].split('&'))
    gs = want['grade'].split('|')
    return band_of(gs), gs, want.get('strand', '')


def band_of(grades):
    return grades[0] if len(grades) == 1 else '%s-%s' % (grades[0], grades[-1])


def _band_grades(slug, band):
    gs = stamp.prog_grades(slug)
    if '-' not in band:
        return [band]
    a, b = band.split('-')
    return gs[gs.index(a):gs.index(b) + 1] if a in gs and b in gs else []


def slice_files(slug, band, strand):
    gs = _band_grades(slug, band)
    if not gs:
        return []
    return ['data/progressions/%s.csv#grade=%s&strand=%s' % (f, '|'.join(gs), strand)
            for f in stamp.PROG_FILES.get(slug, (slug,))]


def slices_for_band(slug, grades):
    """The chain slice nodes a grade-band progression read covers (every course of the subject on exactly that band)."""
    if not is_chain_subject(slug):
        return []
    out = []
    for c in chain_courses():
        b, gs, st = _course_filter(c)
        if gs == list(grades) and st:
            n = 'prog:%s:%s:%s' % (slug, b, st)
            if n not in out:
                out.append(n)
    return out


def prog_node(course):
    b, _, st = _course_filter(course)
    return 'prog:%s:%s:%s' % (CHAIN[_meta()[course]['subject']], b, st)


def _sec_dir(sec):
    n, m = sec.split('.')
    return 'u%02d-%s' % (int(n), m)


def section_files(course, sec):
    plan = 'docs/courses/%s/%s.md' % (course, _sec_dir(sec))
    if not (stamp.ROOT / plan).exists():
        return []
    d = stamp.ROOT / 'courses' / course / _sec_dir(sec)
    pieces = sorted(Path(x).relative_to(stamp.ROOT).as_posix() for x in glob.glob(str(d / '*.md'))
                    if not re.fullmatch(r'd\d{3}[a-z]?\.md', Path(x).name))
    return [plan] + pieces


def _days(course):
    f = stamp.ROOT / 'data' / 'plans' / course / 'days.csv'
    if not f.exists():
        return []
    with io.open(f, encoding='utf-8', newline='') as fh:
        return list(csv.DictReader(fh))


def tree(course):
    """[(node, parent)] for one course, top down."""
    pn, fr, ss = prog_node(course), 'frame:' + course, 'ss:' + course
    out = [(pn, None), (fr, pn), (ss, fr)]
    units, secs, days = [], [], []
    for r in _days(course):
        st, sec, d = r['stretch'].strip(), r['unit'].strip(), r['day'].strip()
        if st.isdigit() and 'unit:%s:%d' % (course, int(st)) not in units:
            units.append('unit:%s:%d' % (course, int(st)))
        if st.isdigit() and re.fullmatch(r'\d+\.\d+', sec) and ('section:%s:%s' % (course, sec), st) not in secs:
            secs.append(('section:%s:%s' % (course, sec), st))
        if d.isdigit():
            days.append(('day:%s:%d' % (course, int(d)),
                         'section:%s:%s' % (course, sec) if st.isdigit() and re.fullmatch(r'\d+\.\d+', sec) else ss))
    out += [(u, ss) for u in units]
    out += [(s, 'unit:%s:%d' % (course, int(st))) for s, st in secs]
    return out + days


_parents = {}


def parent_of(node):
    if node.startswith('prog:'):
        return None
    c = node.split(':')[1]
    if c not in _parents:
        _parents[c] = dict(tree(c))
    return _parents[c].get(node)


def ancestors(node):
    out, p = [], parent_of(node)
    while p:
        out.append(p)
        p = parent_of(p)
    return out


# ---------------------------------------------------------------- anchors and green

def _fh(files, hashes):
    return '; '.join('%s@%s' % (f, h) for f, h in zip(files, hashes))


def _unfh(s):
    return dict(x.rsplit('@', 1) for x in s.split('; ') if '@' in x) if s else {}


def _rows_of(node):
    return [r for r in stamp.rows() if r['node'] == node]


def latest_anchor(node):
    """The anchor of the node's latest row when it passed, else ''."""
    r = stamp.latest().get(node)
    return (r.get('anchor') or '') if r and (r.get('result') or 'pass') == 'pass' else ''


def anchor_for(node, files, hashes, result, kind, ripple):
    """(anchor, parents) for a new stamp row of a chain node (stamp.add calls this)."""
    if result != 'pass':
        return '', ''
    prev = latest_anchor(node)
    anchor = prev if (prev and (kind == 'mechanical' or (kind == 'delta' and not ripple))) else _fh(files, hashes)
    p = parent_of(node)
    if kind == 'mechanical':
        old = stamp.latest().get(node) or {}
        return anchor, old.get('parents') or ''
    return anchor, ('%s=%s' % (p, latest_anchor(p))) if p else ''


def recorded_parent(node):
    r = stamp.latest().get(node)
    if not r or not r.get('parents'):
        return ''
    return r['parents'].split('=', 1)[1]


_green = {}


def green(node):
    """True when the node's own stamp holds and its parent is green and unmoved since this node was read."""
    if node in _green:
        return _green[node]
    ok = stamp.state(node) == 'held'
    p = parent_of(node)
    if ok and p:
        ok = green(p) and bool(latest_anchor(p)) and recorded_parent(node) == latest_anchor(p)
    _green[node] = ok
    return ok


def chain_state(node):
    """green; open (every node above is green: work and reads may happen here); blocked."""
    if green(node):
        return 'green'
    return 'open' if all(green(a) for a in ancestors(node)) else 'blocked'


def reset():
    global _green, _parents
    _green, _parents = {}, {}
    stamp._latest = None


@contextlib.contextmanager
def at_root(root):
    """Work on another checkout (the base commit's worktree)."""
    keep = stamp.ROOT, stamp.STAMPS
    stamp.ROOT, stamp.STAMPS = Path(root), Path(root) / 'data' / 'plans' / 'stamps.csv'
    reset()
    try:
        yield
    finally:
        stamp.ROOT, stamp.STAMPS = keep
        reset()


# ---------------------------------------------------------------- old text, diffs, mechanical edits

def _git(*a, root=None):
    return subprocess.run(['git', '-C', str(root or stamp.ROOT)] + list(a), capture_output=True, text=False).stdout


def _slice_text(rel, data):
    """The text stamp.file_hash hashes, for bytes of the whole file."""
    data = data.replace(b'\r\n', b'\n')
    if '#' not in rel:
        return data.decode('utf-8', 'replace')
    import tempfile
    with tempfile.TemporaryDirectory() as t:
        keep = stamp.ROOT
        try:
            stamp.ROOT = Path(t)
            p = Path(t) / rel.split('#')[0]
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
            return _filtered(rel)
        finally:
            stamp.ROOT = keep


def _filtered(rel):
    """The filtered text of a 'x.csv#...' path now (the same rows stamp.file_hash keeps)."""
    import hashlib
    data = stamp._path(rel).read_bytes().replace(b'\r\n', b'\n')
    spec = rel.split('#', 1)[1]
    rd = list(csv.reader(io.StringIO(data.decode('utf-8-sig'))))
    if '=' in spec:
        want = dict(kv.split('=', 1) for kv in spec.split('&'))
        idx = {k: rd[0].index(k) for k in want if rd and k in rd[0]}
        keep = [r for r in rd[1:] if len(idx) == len(want) and all(
            len(r) > idx[k] and r[idx[k]].strip() in v.split('|') for k, v in want.items())]
    else:
        col = rd[0].index('grade') if rd and 'grade' in rd[0] else None
        keep = [r for r in rd[1:] if col is not None and len(r) > col and r[col].strip() == spec]
    out = io.StringIO()
    csv.writer(out, lineterminator='\n').writerows(([rd[0]] if rd else []) + keep)
    assert hashlib.sha256(out.getvalue().encode('utf-8')).hexdigest()[:16] == stamp.file_hash(rel)
    return out.getvalue()


def text_now(rel):
    if '#' in rel:
        return _filtered(rel)
    f = stamp._path(rel)
    return f.read_bytes().replace(b'\r\n', b'\n').decode('utf-8', 'replace') if f.exists() else ''


def text_at(rel, h):
    """The text of a file (or slice) whose stamp hash was h, found in git history; None when no commit has it."""
    import hashlib
    if stamp.file_hash(rel) == h:
        return text_now(rel)
    path = rel.split('#')[0]
    for c in _git('log', '--format=%H', '--', path).decode().split():
        data = _git('show', '%s:%s' % (c, path))
        if not data:
            continue
        t = _slice_text(rel, data)
        if hashlib.sha256((t.encode('utf-8') if '#' in rel else data.replace(b'\r\n', b'\n'))).hexdigest()[:16] == h:
            return t
    return None


TOKEN = re.compile(r"[\w'’]+(?:-[\w'’]+)*|[^\w\s]")
GEN = re.compile(r'<!-- gen:.*?<!-- /gen -->', re.S)


def tokens(t):
    return TOKEN.findall(GEN.sub(' ', t))


def changed_words(a, b):
    """How many tokens differ between two texts, and how many tokens the old one had."""
    ta, tb = tokens(a), tokens(b)
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    return sum(max(i2 - i1, j2 - j1) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != 'equal'), max(len(ta), 1)


_vocab = None


def vocab():
    """Every word written anywhere in the curriculum now: a misspelling is a word that appears nowhere else."""
    global _vocab
    if _vocab is None:
        _vocab = set()
        pats = ('docs/courses/**/*.md', 'courses/**/*.md', 'data/progressions/*.csv', 'data/plans/*/days.csv')
        for pat in pats:
            for f in glob.glob(str(stamp.ROOT / pat), recursive=True):
                try:
                    _vocab.update(w.lower() for w in re.findall(r'[A-Za-z]+', Path(f).read_text(encoding='utf-8')))
                except (OSError, UnicodeDecodeError):
                    pass
    return _vocab


def _lev(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def _us_words():
    try:
        import us_spelling
        return us_spelling.WORDS
    except Exception:  # noqa: BLE001 - the list is a nicety; without it only typos and case pass
        return {}


def mechanical(a, b, others=None):
    """(True, why) when b differs from a only by spelling, punctuation, case, whitespace or generated tables.
    Never: a digit, an id or code, a negation or modal, more than MECH_CAP words. others: the vocabulary to test a
    misspelling against (default: the whole curriculum)."""
    ta, tb = tokens(a), tokens(b)
    if ta == tb:
        return True, 'whitespace or generated tables only'
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    n, why, us = 0, [], _us_words()
    voc = vocab() if others is None else others
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            continue
        old, new = ta[i1:i2], tb[j1:j2]
        near = ta[max(i1 - 1, 0):i2 + 1] + tb[max(j1 - 1, 0):j2 + 1]
        if any(re.search(r'\d', t) for t in near):
            return False, 'a change next to a number: %s -> %s' % (' '.join(old), ' '.join(new))
        n += max(len(old), len(new))
        if n > MECH_CAP:
            return False, 'more than %d words changed' % MECH_CAP
        if all(not re.search(r'\w', t) for t in old + new):
            why.append('punctuation %r -> %r' % (''.join(old), ''.join(new)))
            continue
        if op != 'replace' or len(old) != 1 or len(new) != 1:
            return False, 'words added or removed: %r -> %r' % (' '.join(old), ' '.join(new))
        o, w = old[0], new[0]
        if not (o.replace("'", '').replace('’', '').isalpha() and w.replace("'", '').replace('’', '').isalpha()):
            return False, 'an id or code changed: %s -> %s' % (o, w)
        lo, lw = o.lower(), w.lower()
        if lo == lw:
            why.append('case %s -> %s' % (o, w))
        elif us.get(lo) == lw:
            why.append('US spelling %s -> %s' % (o, w))
        elif lo.strip("'’") in NEGATIONS or lw.strip("'’") in NEGATIONS:
            return False, 'a word that carries meaning changed: %s -> %s' % (o, w)
        elif len(lo) >= 4 and _lev(lo, lw) <= 2 and lo not in voc:
            why.append('misspelling %s -> %s' % (o, w))
        else:
            return False, 'a real word changed: %s -> %s' % (o, w)
    return True, '; '.join(why)


# ---------------------------------------------------------------- re-greens and small-change reads

def _last_full(node):
    for r in reversed(_rows_of(node)):
        if (r.get('result') or 'pass') == 'pass' and not r.get('kind'):
            return r
    return None


def regreen(node, dry=False):
    """Stamp a node green again when every file that moved since its passing stamp moved only mechanically."""
    r = stamp.latest().get(node)
    if not in_chain(node):
        return False, 'not a chain node'
    if not r or (r.get('result') or 'pass') != 'pass':
        return False, 'no passing read to carry: it needs a full read'
    if stamp.state(node) != 'changed':
        return False, 'nothing to re-green (%s)' % stamp.state(node)
    fs, hs = r['files'].split('; '), r['hashes'].split('; ')
    if fs != stamp.files_of(node):
        return False, 'its files changed (a piece added or removed): it needs a read'
    why = []
    for f, h in zip(fs, hs):
        if stamp.file_hash(f) == h:
            continue
        old = text_at(f, h)
        if old is None:
            return False, '%s: the text that was read is not in git history; it needs a read' % f
        ok, w = mechanical(old, text_now(f))
        if not ok:
            return False, '%s: %s' % (f, w)
        why.append('%s: %s' % (f, w))
    if not dry:
        stamp.add(node, r['report'], 'mechanical re-green (chain.py)', files=fs, result='pass', kind='mechanical')
        reset()
    return True, '; '.join(why)


def drift(node):
    """Share of words changed since the node's last full passing read, or None when that text is not found."""
    r = _last_full(node)
    if not r:
        return None
    ch = tot = 0
    for f, h in zip(r['files'].split('; '), r['hashes'].split('; ')):
        old = text_at(f, h)
        if old is None:
            return None
        c, t = changed_words(old, text_now(f))
        ch, tot = ch + c, tot + t
    for f in stamp.files_of(node):
        if f not in r['files'].split('; '):
            c, t = changed_words('', text_now(f))
            ch, tot = ch + c, tot + max(t, 1)
    return ch / max(tot, 1)


def delta_ready(node):
    d = drift(node)
    if not in_chain(node):
        sys.exit('chain: %s is not in a chain course' % node)
    if d is None:
        sys.exit('chain: %s has no full passing read whose text git still holds: read it in full' % node)
    if d > DRIFT_CAP:
        sys.exit('chain: %s changed %.0f%% since its last full read (cap %.0f%%): read it in full'
                 % (node, d * 100, DRIFT_CAP * 100))
    return d


def _udiff(a, b, name):
    return ''.join(difflib.unified_diff(a.splitlines(True), b.splitlines(True), name + ' (read)', name + ' (now)', n=2))


def delta_info(node):
    """The line JSON for a small-change read: the node's files and hashes, its diff since the last full read, and the
    diff of its parent since the parent text this node was read against."""
    d = delta_ready(node)
    full = _last_full(node)
    fs = stamp.files_of(node)
    diffs = []
    for f, h in zip(full['files'].split('; '), full['hashes'].split('; ')):
        diffs.append(_udiff(text_at(f, h) or '', text_now(f), f))
    p = parent_of(node)
    pdiff = []
    if p:
        was, now = _unfh(recorded_parent(node)), _unfh(latest_anchor(p))
        for f, h in now.items():
            if was.get(f) != h:
                old = text_at(f, was[f]) if f in was else ''
                pdiff.append(_udiff(old or '', text_at(f, h) or '', f))
    brief = ('A small-change read. The node was read in full and passed (%s). Read only what changed: its own diff '
             'and the diff of its parent since it was read. Answer: STATUS: PASS or STATUS: FAIL (hard faults only, '
             'AGENTS.md), then RIPPLE: none (nothing below this node is affected) or RIPPLE: yes (name what below '
             'needs a look). Keep the read-hashes and read-kind footers.' % full['report'])
    return {'nodes': {node: {f: stamp.file_hash(f) for f in fs}}, 'what': 'a small-change read of %s' % node,
            'kind': 'delta', 'drift': round(d, 3), 'brief': brief, 'diff': ''.join(diffs), 'parent_diff': ''.join(pdiff),
            'footer': '<!-- read-kind delta -->'}


# ---------------------------------------------------------------- the queue

def full_line(node):
    p = node.split(':')
    if p[0] == 'prog':
        return 'prog %s %s %s' % (p[1], ','.join(_band_grades(p[1], p[2])), p[3])
    if p[0] in ('frame', 'ss'):
        return 'scope %s' % p[1]
    if p[0] == 'unit':
        return 'unit %s %s' % (p[1], p[2])
    if p[0] == 'section':
        return 'section %s %s' % (p[1], p[2])
    return 'days %s %s-%s' % (p[1], p[2], p[2])


def next_line(node):
    """The cheapest read that can turn an open node green, or None when there is nothing to read yet."""
    if not all(stamp._path(f).exists() for f in stamp.files_of(node)) or not stamp.files_of(node):
        return None
    s = stamp.state(node)
    r = stamp.latest().get(node)
    if s == 'changed' and regreen(node, dry=True)[0]:
        return 'regreen %s' % node
    if s in ('changed', 'held') and r and _last_full(node):
        d = drift(node)
        if d is not None and d <= DRIFT_CAP and (s == 'changed' or recorded_parent(node)):
            return 'delta %s' % node
    return full_line(node)


def queue():
    lines = []
    for c in chain_courses():
        days = []
        for n, _ in tree(c):
            if chain_state(n) != 'open':
                continue
            ln = next_line(n)
            if ln and ln.startswith('days '):
                days.append(n)
            elif ln and ln not in lines:
                lines.append(ln)
        run = []
        for n in days + [None]:
            d = int(n.split(':')[2]) if n else 0
            sec = parent_of(n) if n else None
            if run and (not n or len(run) == stamp.DAYS_A_LINE or d != run[-1][0] + 1 or sec != run[0][1]):
                lines.append('days %s %d-%d' % (c, run[0][0], run[-1][0]))
                run = []
            if n:
                run.append((d, sec))
    return lines


# ---------------------------------------------------------------- the lock

def nodes_of_path(path, base_root):
    """The chain nodes a changed path touches. Progression files: the course slices whose rows differ from the base."""
    p = path.split('/')
    out = []
    if path.startswith('data/progressions/') and path.endswith('.csv'):
        name = p[-1][:-4]
        for c in chain_courses():
            n = prog_node(c)
            fs = stamp.files_of(n)
            if not any(f.split('#')[0] == path for f in fs):
                continue
            now = [stamp.file_hash(f) for f in fs]
            with at_root(base_root):
                was = [stamp.file_hash(f) for f in fs]
            if now != was and n not in out:
                out.append(n)
        del name
        return out
    course = None
    if len(p) >= 3 and p[0] == 'docs' and p[1] == 'courses':
        course = p[2]
    elif len(p) >= 3 and p[0] == 'data' and p[1] == 'plans':
        course = p[2]
    elif len(p) >= 2 and p[0] == 'courses':
        course = p[1]
    if not course or not is_chain(course):
        return []
    leaf = p[-1]
    m = re.fullmatch(r'd(\d{3})[a-z]?\.md', leaf)
    if p[0] == 'courses' and m:
        return ['day:%s:%d' % (course, int(m.group(1)))]
    if p[0] == 'courses' and len(p) == 4 and re.fullmatch(r'u\d{2}-\d+', p[2]):
        return ['section:%s:%d.%s' % (course, int(p[2][1:3]), p[2].split('-')[1])]
    if p[0] == 'docs' and len(p) == 4:
        if leaf == 'frame.md':
            return ['frame:' + course]
        m = re.fullmatch(r's(\d{2})\.md', leaf)
        if m:
            return ['unit:%s:%d' % (course, int(m.group(1)))]
        m = re.fullmatch(r'u(\d{2})-(\d+)\.md', leaf)
        if m:
            return ['section:%s:%d.%s' % (course, int(m.group(1)), m.group(2))]
    if p[0] == 'data' and leaf != 'days.csv' and leaf.endswith('.csv'):
        return _csv_nodes(path, course, base_root)
    return ['ss:' + course]           # days.csv, the scope and sequence, course-wide pages and defaults


def _csv_nodes(path, course, base_root):
    """A course CSV other than days.csv: the day or section of each changed row; the scope and sequence otherwise."""
    def rd(root):
        f = Path(root) / path
        if not f.exists():
            return []
        with io.open(f, encoding='utf-8-sig', newline='') as fh:
            return [tuple(sorted(r.items())) for r in csv.DictReader(fh)]
    a, b = set(rd(base_root)), set(rd(stamp.ROOT))
    out = []
    for row in a ^ b:
        r = dict(row)
        d, u = (r.get('day') or '').strip(), (r.get('unit') or r.get('section') or '').strip()
        n = 'day:%s:%d' % (course, int(d)) if d.isdigit() else \
            'section:%s:%s' % (course, u) if re.fullmatch(r'\d+\.\d+', u) else 'ss:' + course
        if n not in out:
            out.append(n)
    return out


def lock(base, head='HEAD'):
    """[(path, node, the first node above it that is not green on the base)] for every change that the lock refuses."""
    names = _git('diff', '--name-only', '%s...%s' % (base, head)).decode().split()
    import tempfile
    t = tempfile.mkdtemp(prefix='chain-base-')
    _git('worktree', 'add', '--detach', '-f', t, base)
    try:
        touched = []
        for path in names:
            for n in nodes_of_path(path, t):
                touched.append((path, n, ancestors(n)))
        bad = []
        with at_root(t):
            for path, n, anc in touched:
                stop = next((a for a in reversed(anc) if not green(a)), None)
                if stop:
                    bad.append((path, n, stop))
        return bad, len(touched)
    finally:
        _git('worktree', 'remove', '--force', t)


# ---------------------------------------------------------------- status and issues

def layer_of(node):
    return node.split(':')[0]


def layers(course):
    """[(layer, title, state, [(node, chain state, own state)])] for one course; a layer is green when every node in
    it is, open when any node in it is open, blocked otherwise (an empty layer below the scope is blocked)."""
    t = tree(course)
    out = []
    for k, title in LAYER_NAMES:
        ns = [(n, chain_state(n), stamp.state(n)) for n, _ in t if layer_of(n) == k]
        st = 'green' if ns and all(s == 'green' for _, s, _ in ns) else \
            'open' if any(s == 'open' for _, s, _ in ns) else 'blocked'
        out.append((k, title, st, ns))
    return out


REPO = os.environ.get('GITHUB_REPOSITORY', 'LochLogic/curioclass')
LABELS = {'chain': ('5319e7', 'Course chain: a course layer (Arts and Music test)'),
          'chain: green': ('0e8a16', 'Every node in this layer is read and green'),
          'chain: open': ('fbca04', 'The highest layer that is not green: work and reads happen here'),
          'chain: blocked': ('d4d4d4', 'Waits for a layer above to turn green')}


def _gh(*a, data=None):
    import time
    if '-X' in a and a[a.index('-X') + 1] != 'GET':
        time.sleep(1.0)               # GitHub's limit on content writes: keep a first run of 140 issues under it
    cmd = ['gh', 'api'] + list(a)
    r = subprocess.run(cmd + (['--input', '-'] if data is not None else []), capture_output=True, text=True,
                       input=json.dumps(data) if data is not None else None)
    if r.returncode:
        raise RuntimeError('gh api %s: %s' % (' '.join(a), r.stderr.strip()[:300]))
    return json.loads(r.stdout) if r.stdout.strip() else None


def _body(course, title, ln, row=None):
    k, name, st, ns = row if row else (None, None, None, None)
    mark = '<!-- chain-node: %s:%s -->' % (course, k or 'course')
    if row is None:
        lines = ['Course chain for **%s**. Work goes top down: only a layer whose layers above are all green can change '
                 '(AGENTS.md, "Course chain"). This issue and its sub-issues are kept by the chain workflow from '
                 '`scripts/chain.py status %s`; do not edit them by hand.' % (title, course), '',
                 '| Layer | State | Green | Nodes |', '|---|---|---|---|']
        for k2, n2, s2, ns2 in ln:
            lines.append('| %s | %s | %d | %d |' % (n2, s2, sum(1 for x in ns2 if x[1] == 'green'), len(ns2)))
        return '\n'.join(lines + ['', mark])
    lines = ['%s of **%s**: **%s**.' % (name, title, st), '']
    if st == 'blocked':
        lines.append('Waits for the layer above to turn green.')
    elif st == 'open':
        lines.append('Next reads (`scripts/chain.py queue` lists them for every course):')
        nx = [next_line(n) for n, s, _ in ns if s == 'open']
        lines += ['- `%s`' % x for x in dict.fromkeys(x for x in nx if x)][:30] or ['- (nothing written yet to read)']
    lines += ['', '| Node | Chain | Own stamp |', '|---|---|---|']
    lines += ['| `%s` | %s | %s |' % (n, s, o) for n, s, o in ns[:200]]
    if len(ns) > 200:
        lines.append('| ... %d more | | |' % (len(ns) - 200))
    return '\n'.join(lines + ['', mark])


def issues(apply=False):
    """Make the course issues and their layer sub-issues match the tree: create the missing ones, rewrite bodies and
    state labels, close green ones and reopen the rest. Returns the actions (printed; done only with apply)."""
    acts = []
    have = {}
    if apply:
        for name, (color, desc) in LABELS.items():
            try:
                _gh('repos/%s/labels' % REPO, '-X', 'POST', '-f', 'name=' + name, '-f', 'color=' + color,
                    '-f', 'description=' + desc)
            except RuntimeError:
                pass
        page = 1
        while True:
            got = _gh('repos/%s/issues?labels=chain&state=all&per_page=100&page=%d' % (REPO, page))
            for i in got:
                m = re.search(r'<!-- chain-node: ([^ ]+) -->', i.get('body') or '')
                if m:
                    have[m.group(1)] = i
            if len(got) < 100:
                break
            page += 1
    meta = _meta()
    for c in chain_courses():
        title = meta[c]['title']
        ln = layers(c)
        want = [('%s:course' % c, 'Course chain: %s' % title, _body(c, title, ln),
                 'green' if all(x[2] == 'green' for x in ln) else 'open')]
        for row in ln:
            want.append(('%s:%s' % (c, row[0]), '%s: %s' % (title, row[1].lower()), _body(c, title, ln, row), row[2]))
        made = {}
        for key, ttl, body, st in want:
            labels = ['chain', 'chain: ' + st]
            i = have.get(key)
            if not i:
                acts.append('create %s (%s)' % (key, st))
                if apply:
                    i = _gh('repos/%s/issues' % REPO, '-X', 'POST', data={'title': ttl, 'body': body, 'labels': labels})
                    made[key] = i
                    if st == 'green':
                        _gh('repos/%s/issues/%d' % (REPO, i['number']), '-X', 'PATCH',
                            data={'state': 'closed', 'state_reason': 'completed'})
                continue
            cur = sorted(x['name'] for x in i.get('labels', []))
            closed = st == 'green'
            if (i.get('body') or '').strip() != body.strip() or cur != sorted(labels) or \
                    (i['state'] == 'closed') != closed or i['title'] != ttl:
                acts.append('update #%d %s (%s)' % (i['number'], key, st))
                if apply:
                    d = {'title': ttl, 'body': body, 'labels': labels, 'state': 'closed' if closed else 'open'}
                    if closed:
                        d['state_reason'] = 'completed'
                    _gh('repos/%s/issues/%d' % (REPO, i['number']), '-X', 'PATCH', data=d)
        if apply:
            top = have.get('%s:course' % c) or made.get('%s:course' % c)
            linked = {x['id'] for x in _gh('repos/%s/issues/%d/sub_issues?per_page=100' % (REPO, top['number']))}
            prev = None
            for k, _ in LAYER_NAMES:
                key = '%s:%s' % (c, k)
                i = have.get(key) or made.get(key)
                if i['id'] not in linked:
                    try:
                        _gh('repos/%s/issues/%d/sub_issues' % (REPO, top['number']), '-X', 'POST',
                            data={'sub_issue_id': i['id']})
                        acts.append('linked %s under the course issue' % key)
                        if prev:
                            _gh('repos/%s/issues/%d/dependencies/blocked_by' % (REPO, i['number']), '-X', 'POST',
                                data={'issue_id': prev['id']})
                    except RuntimeError as e:
                        acts.append('link failed for %s: %s' % (key, e))
                prev = i
    return acts


# ---------------------------------------------------------------- self-test

def self_test():
    import tempfile
    assert mechanical('The colour of a leaf.', 'The color of a leaf.', set())[0]
    assert mechanical('Draw the shpae.', 'Draw the shape.', set())[0]
    assert not mechanical('Draw the shpae.', 'Draw the shape.', {'shpae'})[0]        # 'shpae' is used elsewhere
    assert not mechanical('Do not run.', 'Do now run.', set())[0]                   # negation
    assert not mechanical('Use 5 sticks.', 'Use 6 sticks.', set())[0]               # a number
    assert not mechanical('affect the beat', 'effect the beat', {'affect'})[0]      # two real words
    assert not mechanical('mu-k-respond', 'mu-k-respnd', set())[0]                 # an id
    assert mechanical('Sing, then rest.', 'Sing; then rest.', set())[0]
    assert mechanical('a\n<!-- gen:x -->\n|1|\n<!-- /gen -->\nb', 'a\n<!-- gen:x -->\n|2|\n<!-- /gen -->\nb', set())[0]
    assert not mechanical('Sing it.', 'Sing it twice.', set())[0]                  # a word added
    with tempfile.TemporaryDirectory() as t:
        R = Path(t)
        (R / 'data' / 'plans' / 'demo-k-2').mkdir(parents=True)
        (R / 'data' / 'progressions').mkdir(parents=True)
        (R / 'docs' / 'courses' / 'demo-k-2').mkdir(parents=True)
        (R / 'docs' / 'reviews').mkdir(parents=True)
        (R / 'courses' / 'demo-k-2' / 'u01-1').mkdir(parents=True)
        (R / 'docs' / 'reviews' / 'r.md').write_text('ok\n', encoding='utf-8')
        (R / 'data' / 'plans' / 'course-list.csv').write_text(
            'id,title,subject,grade,core,catalog_id,catalog_key,rows,term,weeks,pins,legacy_plan_id,status\n'
            'demo-k-2,"Demo, K to 2",arts,k-2,,x,x,grade:K|1|2&strand:mu,year,,,,active\n', encoding='utf-8')
        (R / 'data' / 'progressions' / 'arts.csv').write_text(
            'strand,grade,skill_id,notes\nmu,K,a,sing\nmu,1,b,clap\nmu,2,d,hum\nva,K,c,draw\n', encoding='utf-8')
        (R / 'data' / 'plans' / 'demo-k-2' / 'days.csv').write_text(
            'day,stretch,unit\n1,1,1.1\n2,1,1.1\n3,C,\n', encoding='utf-8')
        for f, txt in (('docs/courses/demo-k-2/frame.md', 'frame\n'), ('docs/courses/demo-k-2/scope-and-sequence.md',
                       'ss\n'), ('docs/courses/demo-k-2/s01.md', 'unit\n'), ('docs/courses/demo-k-2/u01-1.md', 'sec\n'),
                       ('courses/demo-k-2/u01-1/d001.md', 'Sing the colour song.\n'),
                       ('courses/demo-k-2/u01-1/card.md', 'card\n')):
            (R / f).write_text(txt, encoding='utf-8')
        subprocess.run(['git', 'init', '-q', t], check=True)
        g = ['git', '-C', t, '-c', 'user.name=t', '-c', 'user.email=t@t']
        subprocess.run(g + ['add', '-A'], check=True)
        subprocess.run(g + ['commit', '-qm', 'base'], check=True)
        with at_root(t):
            global _vocab
            _vocab = set()
            pn = prog_node('demo-k-2')
            assert pn == 'prog:arts-and-music:K-2:mu', pn
            assert stamp.files_of(pn) == ['data/progressions/arts.csv#grade=K|1|2&strand=mu']
            assert stamp.files_of('ss:demo-k-2')[1] == 'data/plans/demo-k-2/days.csv'
            assert stamp.files_of('section:demo-k-2:1.1') == ['docs/courses/demo-k-2/u01-1.md',
                                                               'courses/demo-k-2/u01-1/card.md']
            assert parent_of('day:demo-k-2:1') == 'section:demo-k-2:1.1' and parent_of('day:demo-k-2:3') == 'ss:demo-k-2'
            assert chain_state(pn) == 'open' and chain_state('frame:demo-k-2') == 'blocked'
            assert queue()[0] == 'prog arts-and-music K,1,2 mu'
            assert pn in stamp.line_nodes('prog arts-and-music K,1,2')[0]
            for n in (pn, 'frame:demo-k-2', 'ss:demo-k-2', 'unit:demo-k-2:1', 'section:demo-k-2:1.1', 'day:demo-k-2:1'):
                stamp.add(n, 'docs/reviews/r.md', 'tester')
                reset()
            assert green('day:demo-k-2:1') and chain_state('day:demo-k-2:2') == 'open'
            # a va row changes: the music slice does not move
            (R / 'data' / 'progressions' / 'arts.csv').write_text(
                'strand,grade,skill_id,notes\nmu,K,a,sing\nmu,1,b,clap\nmu,2,d,hum\nva,K,c,paint\n', encoding='utf-8')
            reset()
            assert green('day:demo-k-2:1')
            subprocess.run(g + ['commit', '-qam', 'va'], check=True)
            # a misspelling fix in the day: changed, then re-greened mechanically
            (R / 'courses/demo-k-2/u01-1/d001.md').write_text('Sing the color song.\n', encoding='utf-8')
            reset()
            assert not green('day:demo-k-2:1') and next_line('day:demo-k-2:1') == 'regreen day:demo-k-2:1'
            assert regreen('day:demo-k-2:1')[0] and green('day:demo-k-2:1')
            # the unit plan changes for real: it alone is open; the section and day below are blocked
            (R / 'docs/courses/demo-k-2/s01.md').write_text('unit, with a new goal\n', encoding='utf-8')
            reset()
            assert chain_state('unit:demo-k-2:1') == 'open' and chain_state('day:demo-k-2:1') == 'blocked'
            assert chain_state('day:demo-k-2:3') == 'open'                        # a check day hangs from the scope
            subprocess.run(g + ['add', '-A'], check=True)
            subprocess.run(g + ['commit', '-qm', 'unit'], check=True)
            assert next_line('unit:demo-k-2:1') == 'unit demo-k-2 1'                # 'unit' to 'unit, with a new goal' is >15%
            # a small-change read with no ripple keeps the anchor: the section stays green
            info = stamp.line_info('delta unit:demo-k-2:1') if drift('unit:demo-k-2:1') <= DRIFT_CAP else None
            assert info is None
            rep = R / 'rep.md'
            rep.write_text('STATUS: PASS\nRIPPLE: none\n<!-- read-kind delta -->\n<!-- read-hashes %s -->\n'
                           % json.dumps({'unit:demo-k-2:1': {'docs/courses/demo-k-2/s01.md':
                                                             stamp.file_hash('docs/courses/demo-k-2/s01.md')}}),
                           encoding='utf-8')
            try:
                stamp.accept(str(rep), 'tester')
                raise AssertionError('a delta read past the drift cap was accepted')
            except SystemExit:
                pass
            rep.write_text(rep.read_text(encoding='utf-8').replace('<!-- read-kind delta -->\n', ''), encoding='utf-8')
            stamp.accept(str(rep), 'tester')                                      # a full read: the anchor moves
            reset()
            assert green('unit:demo-k-2:1') and chain_state('section:demo-k-2:1.1') == 'open'
            assert next_line('section:demo-k-2:1.1') == 'delta section:demo-k-2:1.1'   # confirm against the new unit
            # the lock: on this base the section is open, so the section and its pieces may change, a day may not
            subprocess.run(g + ['add', '-A'], check=True)
            subprocess.run(g + ['commit', '-qm', 'read'], check=True)
            subprocess.run(['git', '-C', t, 'checkout', '-qb', 'pr'], check=True)
            (R / 'courses/demo-k-2/u01-1/d002.md').write_text('day two\n', encoding='utf-8')
            (R / 'courses/demo-k-2/u01-1/card.md').write_text('card, fixed\n', encoding='utf-8')
            (R / 'docs/reviews/x.md').write_text('x\n', encoding='utf-8')
            subprocess.run(g + ['add', '-A'], check=True)
            subprocess.run(g + ['commit', '-qm', 'pr'], check=True)
            base = _git('rev-parse', 'HEAD~1').decode().strip()
            bad, n = lock(base)
            assert [(b[1], b[2]) for b in bad] == [('day:demo-k-2:2', 'section:demo-k-2:1.1')], bad
            assert n == 2
            ls = layers('demo-k-2')
            assert [x[2] for x in ls] == ['green', 'green', 'green', 'green', 'open', 'open'], [x[2] for x in ls]
            assert len(issues(apply=False)) == 7
    print('chain self-test: ok')


def main(a):
    if a == ['--self-test']:
        return self_test()
    ap = argparse.ArgumentParser(prog='chain.py')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('status')
    p.add_argument('course', nargs='?')
    p.add_argument('--all', action='store_true', help='list every node, not only the open ones')
    sub.add_parser('queue')
    p = sub.add_parser('regreen')
    p.add_argument('node')
    p.add_argument('--dry-run', action='store_true')
    p = sub.add_parser('lock')
    p.add_argument('--base', required=True)
    p.add_argument('--report-only', action='store_true', help='print what the lock refuses but exit 0 (override)')
    p = sub.add_parser('issues')
    p.add_argument('--apply', action='store_true')
    o = ap.parse_args(a)
    if o.cmd == 'status':
        for c in [o.course] if o.course else chain_courses():
            print(c)
            for k, title, st, ns in layers(c):
                g = sum(1 for x in ns if x[1] == 'green')
                print('  %-20s %-8s %d of %d green' % (title, st, g, len(ns)))
                for n, s, own in ns:
                    if o.all or s == 'open':
                        print('    %-50s %-8s %s' % (n, s, own))
    elif o.cmd == 'queue':
        print('\n'.join(queue()))
    elif o.cmd == 'regreen':
        ok, why = regreen(o.node, dry=o.dry_run)
        print('%s: %s%s' % (o.node, 'green again' if ok and not o.dry_run else 'mechanical' if ok else 'no', ': ' + why))
        return 0 if ok else 1
    elif o.cmd == 'lock':
        if not _git('rev-parse', '-q', '--verify', o.base + '^{commit}').strip():
            print('chain lock: base %s is not a commit here; skipped' % o.base)
            return 0
        bad, n = lock(o.base)
        for path, node, stop in bad:
            print('chain lock: %s changes %s, but %s above it is not green' % (path, node, stop))
        print('chain lock: %d chain nodes touched, %d refused%s' % (n, len(bad), ' (override: report only)'
                                                                  if bad and o.report_only else ''))
        return 1 if bad and not o.report_only else 0
    elif o.cmd == 'issues':
        for x in issues(apply=o.apply):
            print(x)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]) or 0)
