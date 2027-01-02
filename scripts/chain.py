r"""Course chain: each course of a chain subject is a tree of layers, and only work whose layers above are all green may
change (Lemay, 2026-12-02; the test runs on Arts and Music only).

    python -X utf8 scripts/chain.py status [<course>] [--all]    the tree: every node's own stamp state and chain state
    python -X utf8 scripts/chain.py older <course>               held nodes whose parent changed after their read
    python -X utf8 scripts/chain.py queue [--final]              the next read line for every workable node (--final:
                                                                 the trusted final reads that are ready)
    python -X utf8 scripts/chain.py regreen <node> [--dry-run]   a spelling or punctuation edit turns a node green again
    python -X utf8 scripts/chain.py lock --base <sha>            fail when a change reaches below a layer that is not green
    python -X utf8 scripts/chain.py trust --base <sha>           fail when a change adds a final stamp no trusted commit made
    python -X utf8 scripts/chain.py carry <node>... --why "..."  the owner's call: a contributor read on file counts as final
    python -X utf8 scripts/chain.py issues [--apply]             mirror the tree on GitHub issues (the chain workflow)
    python -X utf8 scripts/chain.py --self-test

The tree of one course (`tree()`): its progression rows (prog:<subject>:<grade or band>; in arts its strand or strands,
prog:arts-and-music:mu) -> frame -> scope and sequence (scope-and-sequence.md and days.csv) -> each unit plan (sNN.md)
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

Trusted final reads (Lemay, 2026-12-03): anyone working from an open issue may write, read and fix a node, but their
passing read only makes it ready (chain state `ready`, the Dashboard's q): green needs a final read, a stamp row with
trust=final (`stamp.py accept --final`). The gate's `trust` step enforces that in git, not by name: every final pass
row a pull request adds must come from a commit GitHub verifies as signed by a TRUSTED_LOGINS account (the signed
commits of Claude's cloud sessions) or a commit signed with a key in data/trust/allowed_signers as it stands on the
base (Claude on the owner's PC; Cory, 2026-12-16), or be a mechanical re-green of a node whose last pass was final; rows on file may
not be edited or removed. A final read that fails records the failure: the node shows red and its layer issue opens
again with the report linked, and the next final read waits until the contributor's own read passes again.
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

# course-list subject -> plan-flow subject slug (stamp.PROG_FILES): every subject can run as a chain
CHAIN = {'arts': 'arts-and-music', 'math': 'math', 'science': 'science', 'social-studies': 'social-studies',
         'ela': 'english-language-arts', 'computer-science': 'computer-science', 'health-pe': 'health-and-pe',
         'library': 'library-and-research-skills', 'sel': 'social-and-emotional-learning',
         'eld': 'english-language-development', 'cte': 'career-and-technical-education',
         'world-languages': 'world-languages'}
# the subjects whose courses run as chains now (the lock, the issues, final reads): every subject outside the four
# core ones (Lemay, 2026-12-08: the open issue workflow covers all work outside math, science, ELA and social studies;
# Arts and Music was the test). World languages stay shelved. Outside arts a course hangs from the grade nodes of its
# subject's progression (prog:<slug>:<grade>); a course over several grades hangs from a band node
# (prog:<slug>:<first>-<last>) that is green only while every grade in it is green. An arts course hangs from its strand
# (prog:arts-and-music:mu, 2026-12-29: a strand is read whole, kindergarten to high school); a course of two strands or
# more hangs from a node that joins them (prog:arts-and-music:va+ma) and is green only while each of them is.
ON = {'arts', 'computer-science', 'health-pe', 'library', 'sel', 'eld', 'cte'}
LAYER_NAMES = (('prog', 'Progression'), ('frame', 'Course frame'), ('ss', 'Scope and sequence'),
               ('unit', 'Unit plans'), ('section', 'Sections'), ('day', 'Days'))
DRIFT_CAP = 0.15     # a small-change read covers at most this share of changed words since the last full read
MECH_CAP = 20        # a mechanical re-green changes at most this many words
TRUSTED_LOGINS = ('claude',)   # signed commits that may add a final read: Claude does every final read (Lemay, 2026-12-03)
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
    return [c for c, r in _meta().items() if r['subject'] in ON and r.get('status', 'active') == 'active']


def is_chain(course):
    r = _meta().get(course)
    return bool(r and r['subject'] in ON)


def is_chain_subject(slug):
    return slug in {CHAIN[s] for s in ON if s in CHAIN}


def in_chain(node):
    p = node.split(':')
    if p[0] == 'prog':
        if p[1:2] == [CHAIN['arts']]:     # not the slice nodes of the courses retired on 2026-12-29 (prog:...:K-2:mu)
            return len(p) == 3 and is_chain_subject(p[1]) and set(p[2].split('+')) <= set(ARTS_STRANDS)
        return len(p) == 3 and is_chain_subject(p[1])
    return len(p) >= 2 and is_chain(p[1])


def is_band(node):
    """A node with no stamp of its own, green while every node in it is: a band of grades (prog:<slug>:K-2), or in arts
    the strands of one course (prog:arts-and-music:va+ma)."""
    p = node.split(':')
    return p[0] == 'prog' and len(p) == 3 and ('+' if p[1] == CHAIN['arts'] else '-') in p[2]


def members(node):
    """The grade (in arts, strand) nodes of a band node; the node itself otherwise."""
    if not is_band(node):
        return [node]
    slug, band = node.split(':')[1:]
    if slug == CHAIN['arts']:
        return ['prog:%s:%s' % (slug, s) for s in band.split('+')]
    return ['prog:%s:%s' % (slug, g) for g in _band_grades(slug, band)]


def _course_filter(course):
    """('K-2', ['K', '1', '2']) from the course list's rows column (grade:K|1|2). A course named by a skill prefix
    (prefix:alg1-) or placed step by step (arts, placed:) takes its grade from the grade column."""
    r = _meta()[course]
    want = dict(kv.split(':', 1) for kv in r['rows'].split('&') if ':' in kv)
    gs = (want.get('grade') or r['grade']).split('|')
    return band_of(gs), gs


ARTS_STRANDS = ('mu', 'va', 'th', 'da', 'ma')


def strands(course):
    """An arts course's strands, from the course list's `strand` column (known before its frame or its rows are)."""
    return [s for s in (_meta()[course].get('strand') or '').split('|') if s]


def band_of(grades):
    return grades[0] if len(grades) == 1 else '%s-%s' % (grades[0], grades[-1])


def _band_grades(slug, band):
    gs = stamp.prog_grades(slug)
    if '-' not in band:
        return [band]
    a, b = band.split('-')
    return gs[gs.index(a):gs.index(b) + 1] if a in gs and b in gs else []


def prog_node(course):
    slug = CHAIN[_meta()[course]['subject']]
    return 'prog:%s:%s' % (slug, '+'.join(strands(course)) if slug == CHAIN['arts'] else _course_filter(course)[0])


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
    return dict(x.rsplit('@', 1) for x in re.split(r'; | \| ', s) if '@' in x) if s else {}   # ' | ' joins a band's grades


def _rows_of(node):
    return [r for r in stamp.live_rows() if r['node'] == node]


def latest_anchor(node):
    """The anchor of the node's latest row when it passed, else '' (a band node: its grades' anchors, joined)."""
    if is_band(node):
        got = [latest_anchor(m) for m in members(node)]
        return ' | '.join(got) if got and all(got) else ''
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
    if kind in ('carried', 'codex'):
        # a carry files the same read again as final: it keeps that read's anchor and the parent it saw, so the
        # layers below, read against that anchor, stay in step (a fresh anchor would leave them all out of date)
        old = stamp.held_row(node) or {}
        if old.get('anchor'):
            return old['anchor'], old.get('parents') or (('%s=%s' % (p, latest_anchor(p))) if p else '')
    return anchor, ('%s=%s' % (p, latest_anchor(p))) if p else ''


def recorded_parent(node):
    r = stamp.latest().get(node)
    if not r or not r.get('parents'):
        return ''
    return r['parents'].split('=', 1)[1]


def same_text(a, b):
    """True when two anchors name the same files at the same hashes, in any order: reports list a section's files in
    more than one order, and that alone must not reopen the days below (2026-12-26). '' never matches."""
    cut = lambda s: sorted(re.split(r'; | \| ', s))
    return bool(a) and bool(b) and (a == b or cut(a) == cut(b))


_green = {}


def green(node):
    """True when the node's own stamp holds from a final read and its parent is green and unmoved since this node was
    read."""
    if node in _green:
        return _green[node]
    if is_band(node):
        _green[node] = bool(members(node)) and all(green(m) for m in members(node))
        return _green[node]
    ok = stamp.state(node) == 'held' and stamp.is_final(stamp.held_row(node))
    p = parent_of(node)
    if ok and p:
        ok = green(p) and same_text(recorded_parent(node), latest_anchor(p))
    _green[node] = ok
    return ok


def chain_state(node):
    """green; ready (every node above is green and a contributor's read passed: the final read is next); open (every
    node above is green: work and reads may happen here); blocked."""
    if green(node):
        return 'green'
    if is_band(node):
        st = [chain_state(m) for m in members(node)]
        return 'ready' if st and all(x in ('green', 'ready') for x in st) else 'open'
    if not all(green(a) for a in ancestors(node)):
        return 'blocked'
    p = parent_of(node)
    held = stamp.state(node) == 'held' and (not p or same_text(recorded_parent(node), latest_anchor(p)))
    return 'ready' if held else 'open'


def _row_commit(r):
    """The oldest commit whose stamp files (stamps.csv or stamps.d/) hold row r, or None."""
    key = '%s,%s,%s,' % (r['node'], r['files'], r['hashes'])
    for c in _git('log', '--reverse', '--format=%H', '-S', r['report'], '--', STAMPS_REL, STAMPS_D_REL).decode().split():
        if any(key in _git('show', '%s:%s' % (c, rel)).decode('utf-8', 'replace') for rel in _stamp_paths(c)):
            return c
    return None


def _hash_at(c, rel):
    import hashlib
    data = _git('show', '%s:%s' % (c, rel.split('#')[0]))
    if not data:
        return 'missing'
    t = _slice_text(rel, data)
    return hashlib.sha256(t.encode('utf-8') if '#' in rel else data.replace(b'\r\n', b'\n')).hexdigest()[:16]


def switch_on_files(node):
    """For a node read before its subject ran as a chain: (files, hashes) to carry when its passing read saw its
    parent's text as it stands and every file the chain adds to it (a scope's days.csv) unchanged since; else None."""
    r = stamp.held_row(node)
    p = parent_of(node)
    if not r or stamp.is_final(r) or not p or not green(p) or recorded_parent(node):
        return None
    c = _row_commit(r)
    if not c:
        return None
    for m in members(p):
        hr = stamp.held_row(m)
        if not hr or any(_hash_at(c, f) != h for f, h in zip(hr['files'].split('; '), hr['hashes'].split('; '))):
            return None
    fs, hs = r['files'].split('; '), r['hashes'].split('; ')
    for f in stamp.files_of(node):
        if f not in fs:
            if _hash_at(c, f) != stamp.file_hash(f):
                return None
            fs.append(f)
            hs.append(stamp.file_hash(f))
    return fs, hs


# Codex passes count as final in the side subjects (Cory, 2026-12-21: "the codex pass can count as long as it's
# marked"): carry(node, why, codex=True) writes kind 'codex' and a reader line that names the Codex pass, so a stamp
# row never shows it as a Claude read. Not math, ELA, science, social studies or arts.
CODEX_FINAL = ON - {'arts'}


def codex_ok(node):
    p = node.split(':')
    slug = p[1] if p[0] == 'prog' else None
    if slug is None:
        r = _meta().get(p[1]) if len(p) >= 2 else None
        return bool(r and r['subject'] in CODEX_FINAL)
    return slug in {CHAIN[s] for s in CODEX_FINAL}


def carry(node, why, codex=False):
    """Carry a ready node's contributor read over as final with no new read (a 'carried' row, the owner's call for reads
    on file before final reads began; with codex, a 'codex' row: a side subject's Codex pass counted as final). It is a final row like any other: only a trusted commit may add it. A node read
    before its subject ran as a chain (no parent recorded) is carried when git shows the read saw its parent's text as
    it stands (switch_on_files)."""
    if is_band(node):
        out = [carry(m, why, codex) for m in members(node) if not green(m)]
        return all(ok for ok, _ in out), '; '.join(w for _, w in out) or 'green already'
    if codex and not codex_ok(node):
        return False, 'not a side subject: a Codex pass counts as final only outside math, ELA, science, social studies and arts'
    r = stamp.held_row(node)
    if chain_state(node) == 'ready':
        fs, hs = r['files'].split('; '), r['hashes'].split('; ')
    else:
        got = switch_on_files(node) if chain_state(node) == 'open' else None
        if not got:
            return False, 'not ready (%s)' % chain_state(node)
        fs, hs = got
    if codex:
        stamp.add(node, r['report'], 'Codex pass counted as final, not a Claude read (%s): %s' % (r['reader'], why),
                  files=fs, hashes=hs, result='pass', kind='codex', trust='final')
    else:
        stamp.add(node, r['report'], 'carried over (%s): %s' % (r['reader'], why), files=fs, hashes=hs, result='pass',
                  kind='carried', trust='final')
    reset()
    return True, 'green, %s from %s' % ('Codex pass' if codex else 'carried', r['report'])


def carry_course(course, why):
    """Carry every ready node of a side-subject course as final, top down, until none is left (a node turns ready only
    when the one above it is green). A node whose passing read is Codex's gets a 'codex' row; one whose passing read
    is Claude's (a contributor or re-check read never marked final) gets a 'carried' row. Returns [(node, why)]."""
    done = []
    while True:
        ready = [m for _, _, _, ns in layers(course) for m, s, _ in ns if s == 'ready' and not is_band(m)]
        added = False
        for m in ready:
            if not codex_ok(m):
                continue
            claude = (stamp.held_row(m) or {}).get('reader', '').startswith('Claude')
            ok, w = carry(m, why, codex=not claude)
            if ok:
                done.append((m, w))
                added = True
        if not added:
            return done


def final_ready(nodes):
    """Refuse a final read (stamp.accept --final) unless every node is a chain node whose latest record is a
    contributor's own passing read of the very text the final read saw (nodes: {node: {file: hash}})."""
    bad = []
    for n, fh in nodes.items():
        r = stamp.held_row(n) if in_chain(n) else None
        if not r:
            bad.append('%s: no contributor read has passed on this text yet' % n if in_chain(n) else
                       '%s: not a chain node' % n)
        elif stamp.is_final(r):
            bad.append('%s: already green from a final read' % n)
        elif dict(zip(r['files'].split('; '), r['hashes'].split('; '))) != dict(fh):
            bad.append('%s: the final read saw other text than the contributor read' % n)
    if bad:
        sys.exit('stamp: not ready for a final read: %s' % '; '.join(bad))


def reset():
    global _green, _parents
    _green, _parents = {}, {}
    stamp._latest = stamp._held = None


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
    if spec.startswith('-'):
        return stamp.drop_columns(data, spec[1:].split(',')).decode('utf-8')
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


def _in_git(r):
    return all(text_at(f, h) is not None for f, h in zip(r['files'].split('; '), r['hashes'].split('; ')))


def delta_base(node):
    """The passing read a small-change read diffs against (2026-12-13, after the Codex lane run): the last full read
    whose text git holds; when a lane's fix and a fresh contributor read came after a final read in a chain, the
    last final read (the final reader reads only what changed since it vouched); when git lost the full read's text
    (its fixes landed in the same commit), the latest passing read whose text git holds."""
    rows = [r for r in _rows_of(node) if (r.get('result') or 'pass') == 'pass' and r.get('kind') != 'mechanical']
    if not rows:
        return None
    last = rows[-1]
    if in_chain(node) and not stamp.is_final(last):
        fin = [r for r in rows if stamp.is_final(r)]
        if fin and _in_git(fin[-1]):
            return fin[-1]
    full = _last_full(node)
    if full and _in_git(full):
        return full
    for r in reversed(rows):
        if _in_git(r):
            return r
    return None


def _no_version(text):
    """A day file without its front-matter `version:` line: the status day_version.py moves, which no read judges."""
    return re.sub(r'(?m)^version:[^\n]*\n?', '', (text or '').replace('\r\n', '\n'), count=1)


def regreen(node, dry=False):
    """Stamp a node green again when every file that moved since its passing stamp moved only mechanically."""
    r = stamp.latest().get(node)
    if not tracked(node):
        return False, 'not a course node'
    if not r or (r.get('result') or 'pass') != 'pass':
        return False, 'no passing read to carry: it needs a full read'
    fs, hs = r['files'].split('; '), r['hashes'].split('; ')
    now = stamp.files_of(node)
    if sorted(f.split('#')[0] for f in fs) == sorted(f.split('#')[0] for f in now):   # an old stamp's file order
        order = {f.split('#')[0]: i for i, f in enumerate(now)}
        fs, hs = map(list, zip(*sorted(zip(fs, hs), key=lambda x: order[x[0].split('#')[0]]))) if fs else (fs, hs)
    if stamp.state(node) == 'held' and fs != now and [f.split('#')[0] for f in fs] == [f.split('#')[0] for f in now]:
        # held under an older spelling (a days.csv stamped with fewer lower columns left out): the text read is the
        # text now, so the new spelling covers a part of what was read. Re-spell it, so a lower layer's later columns
        # leave the scope green (2026-12-15).
        if not dry:
            stamp.add(node, r['report'], 'mechanical re-green (chain.py)', files=now, result='pass', kind='mechanical',
                      trust=r.get('trust') or '')
            reset()
        return True, 're-spelled: %s' % '; '.join(f for f in now if f not in fs)
    if stamp.state(node) != 'changed':
        return False, 'nothing to re-green (%s)' % stamp.state(node)
    if [f.split('#')[0] for f in fs] != [f.split('#')[0] for f in now]:
        return False, 'its files changed (a piece added or removed): it needs a read'
    why = []
    for f, h, nf in zip(fs, hs, now):      # nf: the file as a read covers it now (a days.csv without its shows column)
        if stamp.file_hash(f) == h:
            continue
        old = text_at(f, h)
        if old is None:
            return False, '%s: the text that was read is not in git history; it needs a read' % f
        if nf != f:
            old = _slice_text(nf, old.encode('utf-8'))
        if re.search(r'/d\d{3}[a-z]?\.md$', nf) and _no_version(old) == _no_version(text_now(nf)):
            why.append('%s: version line only (day_version.py: a grade read or sign-off)' % f)   # status, not text read
            continue
        ok, w = mechanical(old, text_now(nf))
        if not ok:
            return False, '%s: %s' % (f, w)
        why.append('%s: %s' % (f, w or 'only columns the layers below write'))
    if not dry:
        stamp.add(node, r['report'], 'mechanical re-green (chain.py)', files=now, result='pass', kind='mechanical',
                  trust=r.get('trust') or '')
        reset()
    return True, '; '.join(why)


def _read_vs_now(node, r):
    """[(file as read now, text that was read, text now)] for a stamp row: a file the read covered under an older
    spelling (a whole days.csv, before its shows column left the scope's stamp) is compared under today's."""
    now = {f.split('#')[0]: f for f in stamp.files_of(node)}
    out = []
    for f, h in zip(r['files'].split('; '), r['hashes'].split('; ')):
        old = text_at(f, h)
        nf = now.pop(f.split('#')[0], f)
        if old is not None and nf != f:
            old = _slice_text(nf, old.encode('utf-8'))
        out.append((nf, old, text_now(nf)))
    return out + [(f, '', text_now(f)) for f in now.values()]


def drift(node):
    """Share of words changed since the node's last full passing read, or None when that text is not found."""
    r = delta_base(node)
    if not r:
        return None
    ch = tot = 0
    for f, old, cur in _read_vs_now(node, r):
        if old is None:
            return None
        c, t = changed_words(old, cur)
        ch, tot = ch + c, tot + (t if old else max(t, 1))
    return ch / max(tot, 1)


def tracked(node):
    """A node a small-change read may cover: any chain node, or a course node (frame down) of any subject. Outside the
    chains a delta read only saves reading: nothing is locked and RIPPLE turns no layer below green or red (Lemay's
    efficiency ask, 2026-12-07)."""
    if in_chain(node):
        return True
    p = node.split(':')
    return p[0] in ('frame', 'ss', 'unit', 'section', 'day') and len(p) >= 2 and p[1] in _meta()


def parent_text(p):
    """files@hashes of a parent node as it stands: a chain node's anchor, else its files (a band's grades) now."""
    if in_chain(p):
        return latest_anchor(p)
    fs = [f for m in members(p) for f in stamp.files_of(m)]
    return _fh(fs, [stamp.file_hash(f) for f in fs]) if fs and all(stamp._path(f).exists() for f in fs) else ''


def parent_record(node):
    """The parents value a passing read of a course node outside the chains records: its parent's text as read."""
    p = parent_of(node)
    t = parent_text(p) if p else ''
    return '%s=%s' % (p, t) if t else ''


def _parent_then(node, full):
    """The parent text a node was last read against: recorded with the read, else (reads filed before 2026-12-07) the
    parent's latest passing stamps on or before that read's date."""
    rec = recorded_parent(node)
    if rec:
        return _unfh(rec)
    out = {}
    for m in members(parent_of(node)):
        rows = [r for r in _rows_of(m) if (r.get('result') or 'pass') == 'pass' and r['date'] <= full['date']]
        if not rows:
            return None
        for r in rows:                  # each file as last read: a later read may have covered fewer files
            out.update(zip(r['files'].split('; '), r['hashes'].split('; ')))
    return out


def older(course):
    """[(node, parent, files)] of the held nodes whose parent text moved since the read, by more than its spelling
    (backlog B7: a compare with the parent's latest stamp row raised false alarms on chain courses, whose reads record
    the parent's anchor). `files` is None when the parent text read is not on record."""
    out = []
    for node, p in tree(course):
        if not p or stamp.state(node) != 'held':
            continue
        r = stamp.latest().get(node)
        was = _parent_then(node, r) if r else None
        if was is None:
            out.append((node, p, None))
            continue
        base = {f.split('#')[0]: (f, h) for f, h in was.items()}
        moved = []
        for f, h in _unfh(parent_text(p)).items():
            wf, wh = (f, was[f]) if f in was else base.get(f.split('#')[0], (None, None))
            if wf is None or (wf, wh) == (f, h):
                continue
            old = text_at(wf, wh)
            if old is not None and wf != f:
                old = _slice_text(f, old.encode('utf-8'))
            cur = (text_at(f, h) if in_chain(node) else text_now(f)) or ''
            if old is None or not mechanical(old, cur)[0]:
                moved.append(f)
        if moved:
            out.append((node, p, moved))
    return out


def delta_ready(node):
    d = drift(node)
    if not tracked(node):
        sys.exit('chain: %s is not a course node a small-change read can cover' % node)
    if d is None:
        sys.exit('chain: %s has no passing read whose text git still holds: read it in full' % node)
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
    full = delta_base(node)
    fs = stamp.files_of(node)
    diffs = []
    for f, old, cur in _read_vs_now(node, full):
        diffs.append(_udiff(old or '', cur, f))
    p = parent_of(node)
    pdiff, unknown = [], False
    if p:
        was = _unfh(recorded_parent(node)) if in_chain(node) else _parent_then(node, full)
        now = _unfh(parent_text(p))
        if was is None:
            unknown = True
        else:
            base = {wf.split('#')[0]: wf for wf in was}
            for f, h in now.items():
                wf = f if f in was else base.get(f.split('#')[0])      # a band's grades share one file name
                if wf is None and was:        # a parent file not on record with the read: checked as it stands
                    continue
                if wf == f and was[f] == h:
                    continue
                old = text_at(wf, was[wf]) if wf else ''
                if old and wf != f:           # read under an older spelling (a whole days.csv): compare as read now
                    old = _slice_text(f, old.encode('utf-8'))
                cur = (text_at(f, h) if in_chain(node) else text_now(f)) or ''
                if old != cur:
                    pdiff.append(_udiff(old or '', cur, f))
    brief = ('A small-change read. The node was read and passed (%s). Read only what changed: its own diff '
             'and the diff of its parent since it was read. Answer: STATUS: PASS or STATUS: FAIL (hard faults only, '
             'AGENTS.md; a disagreement with a layer below is listed under "For the lower layers", never failed), '
             'then RIPPLE: none (nothing below this node is affected) or RIPPLE: yes (name what below needs a look). '
             'Keep the read-hashes and read-kind footers.' % full['report'])
    if unknown:
        brief += (' The parent text this node was read against is not on record: check the changed lines against '
                  'the parent (%s) as it stands.' % p)
    return {'nodes': {node: {f: stamp.file_hash(f) for f in fs}}, 'what': 'a small-change read of %s' % node,
            'kind': 'delta', 'drift': round(d, 3), 'brief': brief, 'diff': ''.join(diffs), 'parent_diff': ''.join(pdiff),
            'footer': '<!-- read-kind delta -->'}


# ---------------------------------------------------------------- the queue

def full_line(node):
    p = node.split(':')
    if p[0] == 'prog':
        return 'prog %s %s' % (p[1], p[2])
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
    if node.startswith('prog:') and not any('\n' in text_now(f).strip() for f in stamp.files_of(node)):
        return None                         # the file holds its header and none of these rows yet
    s = stamp.state(node)
    r = stamp.latest().get(node)
    if s == 'changed' and regreen(node, dry=True)[0]:
        return 'regreen %s' % node
    if s in ('changed', 'held') and r and delta_base(node):
        d = drift(node)
        if d is not None and d <= DRIFT_CAP and (s == 'changed' or recorded_parent(node)):
            return 'delta %s' % node
    return full_line(node)


def queue(final=False):
    """Read lines for the open nodes (a contributor's read), or with final the full lines for the ready nodes (the
    trusted final reads)."""
    lines = []
    for c in chain_courses():
        days = []
        for n in [m for x, _ in tree(c) for m in members(x)]:
            if chain_state(n) != ('ready' if final else 'open'):
                continue
            ln = full_line(n) if final else next_line(n)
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
            for n in members(prog_node(c)):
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


def _covered(node, filed):
    """True when node has a filed final read. A joined node (a grade band, or the strands of one arts course) carries no
    stamp of its own, so every node in it must have one."""
    ms = members(node)
    return bool(ms) and all(m in filed for m in ms)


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
                    bad.append((path, n, stop, anc))
        if bad and head == 'HEAD':
            # A layer above that this same change turns green with its own final read holds for the layers below it
            # (Lemay, 2026-12-15: a new section cannot pass the plan check without its days' items, so section and
            # days land together once both are read). The trust step checks who filed those final reads.
            base_green = {a for *_, anc in bad for a in anc}
            with at_root(t):
                base_green = {a for a in base_green if green(a)}
            reset()
            filed = _filed_final(base, head) | _final_on(base)
            bad = [b for b in bad if not all(green(a) and (a in base_green or _covered(a, filed)) for a in b[3])]
        return [b[:3] for b in bad], len(touched)
    finally:
        _git('worktree', 'remove', '--force', t)


# ---------------------------------------------------------------- trusted final reads

STAMPS_REL = 'data/plans/stamps.csv'
STAMPS_D_REL = stamp.STAMPS_D_REL


def _stamp_paths(rev):
    """The stamp files at a commit, in reading order: stamps.csv, then stamps.d/*.csv by name."""
    d = [x for x in _git('ls-tree', '--name-only', rev, STAMPS_D_REL + '/').decode('utf-8', 'replace').split('\n')
         if x.endswith('.csv')]
    return [STAMPS_REL] + sorted(d)


def _rows_at(rev):
    """[((file, line number), row)] of every stamp file at a commit (a file's header is its line 1)."""
    out = []
    for rel in _stamp_paths(rev):
        txt = _git('show', '%s:%s' % (rev, rel)).decode('utf-8-sig', 'replace')
        lines = txt.splitlines()
        if not lines:
            continue
        head = next(csv.reader([lines[0]]))
        for i, ln in enumerate(lines[1:], 2):
            if ln.strip():
                v = next(csv.reader([ln]))
                out.append(((rel, i), dict(zip(head, v + [''] * (len(head) - len(v))))))
    return out


def _filed_final(base, head='HEAD'):
    """The nodes a change gives a new passing final read (stamp rows at head that the base lacks)."""
    was = {_row_key(r) for _, r in _rows_at(base)}
    return {r['node'] for _, r in _rows_at(head)
            if _row_key(r) not in was and stamp.is_final(r) and (r.get('result') or 'pass') == 'pass'}


def _final_on(base):
    """The nodes the base already holds a passing final read for. A layer above that is green at head counts when its
    final read is on the base (Lemay, 2026-12-15, lock fix: lane text read on a branch and filed to main before the
    lane's own pull request lands; the base text is older, so the node is not green there, but the head text is the one
    that final read passed)."""
    return {r['node'] for _, r in _rows_at(base) if stamp.is_final(r) and (r.get('result') or 'pass') == 'pass'}


def _row_key(r):
    # every column but keys (stamp.py keys --write fills it on older rows) and with absent new columns read as empty
    return tuple((r.get(k) or '') for k in stamp.COLS if k != 'keys')


def _blame(rev, rel=STAMPS_REL):
    """{line number: commit sha} for one stamp file at a commit."""
    out = {}
    for ln in _git('blame', '-l', '-s', rev, '--', rel).decode('utf-8', 'replace').splitlines():
        m = re.match(r'\^?([0-9a-f]{40})\s+(\d+)\)', ln)
        if m:
            out[int(m.group(2))] = m.group(1)
    return out


def github_trusted(sha):
    """(trusted, why) for one commit from the GitHub API: signed, verified, and both its author and committer accounts
    in TRUSTED_LOGINS. A name or an email in the commit proves nothing; GitHub's verification does."""
    try:
        c = _gh('repos/%s/commits/%s' % (REPO, sha))
    except RuntimeError as e:
        return False, 'GitHub could not say who made %s (%s)' % (sha[:8], e)
    v = (c.get('commit') or {}).get('verification') or {}
    a, m = (c.get('author') or {}).get('login'), (c.get('committer') or {}).get('login')
    if v.get('verified') and a in TRUSTED_LOGINS and m in TRUSTED_LOGINS:
        return True, ''
    return False, '%s by %s, %s' % (sha[:8], a or 'an unknown account', 'signed' if v.get('verified') else 'not signed')


SIGNERS_REL = 'data/trust/allowed_signers'
SIGNER_PRINCIPALS = ('claude-pc',)   # Claude on the owner's PC (Cory, 2026-12-16): its signing key is in SIGNERS_REL


def signer_trusted(sha, base):
    """(trusted, why) for one commit signed on the owner's PC: its SSH signature verifies against a SIGNER_PRINCIPALS
    key in SIGNERS_REL as that file stands on base, so a pull request cannot trust itself by adding a key."""
    keys = _git('show', '%s:%s' % (base, SIGNERS_REL))
    if not keys.strip():
        return False, '%s not signed by a trusted key (no %s on the base)' % (sha[:8], SIGNERS_REL)
    import tempfile
    with tempfile.TemporaryDirectory() as t:
        f = os.path.join(t, 'allowed_signers')
        with open(f, 'wb') as h:
            h.write(keys)
        r = subprocess.run(['git', '-C', str(stamp.ROOT), '-c', 'gpg.format=ssh', '-c', 'gpg.ssh.allowedSignersFile=' + f,
                            'verify-commit', sha], capture_output=True, text=True)
    m = re.search(r'Good "git" signature for (\S+)', r.stderr or '')
    if r.returncode == 0 and m and m.group(1) in SIGNER_PRINCIPALS:
        return True, ''
    return False, '%s not signed by a trusted key' % sha[:8]


def default_trusted(base):
    """GitHub's verified signature of a TRUSTED_LOGINS account (Claude's cloud sessions), or a trusted PC key."""
    def trusted(sha):
        ok, why = github_trusted(sha)
        if ok:
            return ok, why
        ok2, _ = signer_trusted(sha, base)
        return (True, '') if ok2 else (False, why)
    return trusted


def _mechanical_carry(row, before):
    """A final row with no trusted commit of its own is still fine when it is a mechanical re-green whose previous pass
    on that node was final and whose files moved only mechanically since (chain.regreen's own test, run again)."""
    prev = next((r for r in reversed(before) if r['node'] == row['node']), None)
    if row.get('kind') != 'mechanical' or not prev or (prev.get('result') or 'pass') != 'pass' or \
            not stamp.is_final(prev) or prev['files'] != row['files'] or prev['report'] != row['report']:
        return False
    for f, h0, h1 in zip(prev['files'].split('; '), prev['hashes'].split('; '), row['hashes'].split('; ')):
        if h0 == h1:
            continue
        a, b = text_at(f, h0), text_at(f, h1)
        if a is None or b is None or not mechanical(a, b)[0]:
            return False
    return True


def trust_check(base, head='HEAD', trusted=None):
    """Problems with the chain rows of stamps.csv a change makes: a final pass row no trusted commit added (and that
    is no mechanical carry), or a row on file edited or removed. trusted(sha) -> (bool, why); GitHub by default."""
    trusted = trusted or default_trusted(base)
    old, new = _rows_at(base), _rows_at(head)
    from collections import Counter
    was = Counter(_row_key(r) for _, r in old if in_chain(r['node']))
    now = Counter(_row_key(r) for _, r in new if in_chain(r['node']))
    bad = ['%s: a stamp row on file was edited or removed (stamps.csv is append-only)' % k[0] for k in was - now]
    added = now - was
    blames, seen, before = {}, {}, []
    for (rel, ln), r in new:
        k = _row_key(r)
        if added.get(k):
            added[k] -= 1
            if stamp.is_final(r) and (r.get('result') or 'pass') == 'pass':
                if rel not in blames:
                    blames[rel] = _blame(head, rel)
                sha = blames[rel].get(ln, '')
                if sha not in seen:
                    seen[sha] = trusted(sha) if sha else (False, 'no commit found')
                ok, why = seen[sha]
                if not ok and not _mechanical_carry(r, before):
                    bad.append('%s: a final read added by %s; only a trusted final reader may turn a node green'
                               % (r['node'], why))
        before.append(r)
    return bad


# ---------------------------------------------------------------- status and issues

def layer_of(node):
    return node.split(':')[0]


def layers(course):
    """[(layer, title, state, [(node, chain state, own state)])] for one course; a layer is green when every node in
    it is, open when any node in it is open, final read when its nodes are all green or ready, blocked otherwise (an
    empty layer below the scope is blocked)."""
    t = tree(course)
    out = []
    for k, title in LAYER_NAMES:
        ns = [(m, chain_state(m), stamp.state(m)) for n, _ in t if layer_of(n) == k for m in members(n)]
        st = 'green' if ns and all(s == 'green' for _, s, _ in ns) else \
            'open' if any(s == 'open' for _, s, _ in ns) else \
            'final read' if ns and all(s in ('green', 'ready') for _, s, _ in ns) else 'blocked'
        out.append((k, title, st, ns))
    return out


REPO = os.environ.get('GITHUB_REPOSITORY', 'LochLogic/curioclass')
LABELS = {'chain': ('5319e7', 'Course chain: a course layer (every subject outside the core four)'),
          'chain: green': ('0e8a16', 'Every node in this layer is read and green'),
          'chain: open': ('fbca04', 'The highest layer that is not green: work and reads happen here'),
          'chain: final read': ('1d76db', 'Contributor reads passed: waits for the trusted final read'),
          'chain: blocked': ('d4d4d4', 'Waits for a layer above to turn green'),
          'chain: queued': ('c5def5', 'Workable, but waits for the grade below to finish this layer first'),
          'arts': ('d93f0b', 'Arts and Music courses'),
          'gemini: next': ('e99695', 'The next Arts and Music job for Gemini: take only issues with this label')}
# The open issue workflow (Lemay, 2026-12-08). A layer issue is outside work (label outside-ok) only while it is the
# course's open layer, the grade below in its family has finished that layer, and the kit is ready for it: the
# subject's profile in data/kits/subjects.csv passes scripts/kit.py's checks for that layer and the subject's pilot
# course has finished the layer (green). The pilot course is the lead's (or its pilot issue's); nothing here is a
# hand entry any more (BRIEFS and HOLD were retired for the kit, 2026-12-08).
_kit_cache = {}


def _kit_subject(course):
    import kit
    try:
        return kit.subject_of(course)
    except SystemExit:
        return None                    # not a frames.csv course (the self-test's demo courses): no kit


def kit_brief(course, k):
    """The command that prints this layer's brief for the course, or None when the kit has none for the layer."""
    import kit
    subj = _kit_subject(course)
    if subj is None:
        return None
    key = (subj, k)
    if key not in _kit_cache:
        _kit_cache[key] = kit.ready(subj, k)[0]
    return ('python -X utf8 scripts/kit.py brief %s write %s <unit>' % (k, course)) if _kit_cache[key] else None


def pilot_pending(course, k, cache=None):
    """(pilot course, its issue) while the subject's pilot has not finished layer k; None once it has."""
    import kit
    subj = _kit_subject(course)
    if subj is None:
        return None
    prof = kit.profiles()[subj]
    pc, issue = kit.OUTSIDE_PILOTS.get((subj, k), (prof.get('pilot_course', ''), prof.get('pilot_issue', '')))
    if not pc or pc not in _meta() or not is_chain(pc):
        return None
    st = {kk: s for kk, _, s, _ in issue_layers(pc, cache)}.get(k)
    return None if st == 'green' else (pc, issue)


# What a layer's work may change ("Files in scope", scripts/outside_scope.py), besides the read records.
SCOPE = {'prog': (), 'frame': ('docs/courses/{c}/frame.md',),
         'ss': ('docs/courses/{c}/scope-and-sequence.md', 'data/plans/{c}/days.csv'),
         'unit': ('docs/courses/{c}/s??.md',),
         'section': ('docs/courses/{c}/u??-*.md', 'courses/{c}/u*/*.md'),
         'day': ('courses/{c}/u*/d???.md',)}
# Arts sections and days come from the core kit, whose jobs also write the ledger and the plan data (2026-12-24); the
# chain lock still judges which layer a row belongs to.
SCOPE_ARTS = {'section': ('docs/courses/{c}/u??-*.md', 'data/plans/{c}/ledger.csv', 'data/plans/{c}/tool-asks.csv'),
              'day': ('courses/{c}/u*/*.md', 'data/plans/{c}/*.csv')}
RECORDS = ('docs/reviews/{c}/**', 'data/plans/stamps.csv', 'data/plans/stamps.d/*.csv')
GRADE_WORDS = re.compile(r'-(kindergarten|grade-\d+|grades-[k0-9]+-to-\d+)$')


def family(course):
    """Courses whose layers go serially up through the grades (Lemay, 2026-12-08: lowest grade or band first): the
    course id without its grade words (health, physical-education, computer-science, ...). In arts, a strand's kindergarten
    to grade 8 courses; an optional set and a high school course wait for nothing (STANDARD.md: no course below is
    needed), so each is its own family."""
    m = _meta()[course]
    if m['subject'] == 'arts':
        alone = m.get('offer') or grade_rank(course) > 8
        return 'arts:' + (course if alone else strands(course)[0])
    return GRADE_WORDS.sub('', course)


def grade_rank(course):
    g = _course_filter(course)[1][0].split('-')[0].upper()      # 'k-2' and '9-12' rank by their first grade
    return -1 if g in ('PK', 'TK') else 0 if g == 'K' else int(g) if g.isdigit() else 99


def issue_layers(course, cache=None):
    """layers() as the issues show them: only the highest layer that is not green is workable (open, or final read);
    the layers below it are blocked; an open layer whose family's grade below has not finished it is queued."""
    cache = {} if cache is None else cache
    if course not in cache:
        cache[course] = layers(course)
    ln = cache[course]
    out, top = [], None
    for i, (k, title, st, ns) in enumerate(ln):
        if top is None and st != 'green':
            top = i
            if st == 'open':
                below = [c for c in chain_courses() if family(c) == family(course) and grade_rank(c) < grade_rank(course)]
                for c in below:
                    if c not in cache:
                        cache[c] = layers(c)
                if any(x[2] not in ('green', 'final read') for c in below for x in cache[c][:i + 1]):
                    st = 'queued'
        elif top is not None:
            st = 'blocked'
        out.append((k, title, st, ns))
    return out


def outside_ok(course, k, st, cache=None):
    if st != 'open' or not kit_brief(course, k):
        return False
    p = pilot_pending(course, k, cache)
    import kit
    return p is None or (p[0] == course and (_kit_subject(course), k) in kit.OUTSIDE_PILOTS)


GEMINI_TRIES = 3      # failed reads in a row before a unit goes back to Claude


def gemini_job(course, k, st, ns, cache=None):
    """The one next job Gemini takes on an Arts and Music layer issue (Lemay, 2026-12-28): (what, the command that
    prints its brief), or None when there is nothing for it to do now. Units go in order, so it is the unit of the
    first section or day that is not green; one that waits for Claude's final read holds the units after it. A failed
    read is fixed before it is read again; after GEMINI_TRIES failed reads in a row the unit waits for Claude."""
    if k not in ('section', 'day') or _kit_subject(course) != 'arts' or not outside_ok(course, k, st, cache):
        return None
    n, s = next(((n, s) for n, s, _ in ns if s != 'green'), (None, None))
    if s != 'open':
        return None
    num = n.split(':')[2]
    if k == 'section':
        unit, what = num.split('.')[0], 'section %s (unit %s)' % (num, num.split('.')[0])
    else:
        rows = csv.DictReader((stamp.ROOT / 'data/plans' / course / 'days.csv').open(encoding='utf-8'))
        unit = next(r['stretch'] for r in rows if r['day'] == num)
        what = 'every lesson of unit %s' % unit
    if stamp.state(n) == 'failed':
        mine = [r for r in stamp.rows() if r['node'] == n]
        fails = next((i for i, r in enumerate(reversed(mine)) if (r.get('result') or 'pass') != 'fail'), len(mine))
        if fails >= GEMINI_TRIES:
            return None
        role = 'fix'
    else:
        role = 'read' if next_line(n) else 'write'
    return '%s %s' % (role, what), 'python -X utf8 scripts/kit.py brief %s %s %s %s' % (k, role, course, unit)


def issue_labels(course, k, st, ns, cache=None):
    """Every label an issue carries; issues() removes any other, so a label added by hand never lasts."""
    return (['chain', 'chain: ' + st] + (['outside-ok'] if outside_ok(course, k, st, cache) else [])
            + (['arts'] if _kit_subject(course) == 'arts' else [])
            + (['gemini: next'] if gemini_job(course, k, st, ns, cache) else []))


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


def _body(course, title, ln, row=None, cache=None):
    k, name, st, ns = row if row else (None, None, None, None)
    mark = '<!-- chain-node: %s:%s -->' % (course, k or 'course')
    if row is None:
        lines = ['Course chain for **%s**. Work goes top down: only the highest layer that is not green is worked, and '
                 'the grades go up one at a time in each family of courses (AGENTS.md, "Course chain"). This issue and '
                 'its layer issues are kept by the chain workflow from `scripts/chain.py status %s`; do not edit them '
                 'by hand. A layer issue appears when its layer becomes workable.' % (title, course), '',
                 '| Layer | State | Green | Nodes |', '|---|---|---|---|']
        for k2, n2, s2, ns2 in ln:
            lines.append('| %s | %s | %d | %d |' % (n2, s2, sum(1 for x in ns2 if x[1] == 'green'), len(ns2)))
        return '\n'.join(lines + ['', mark])
    lines = ['%s of **%s**: **%s**.' % (name, title, st), '']
    job = gemini_job(course, k, st, ns, cache)
    if job:
        lines += ['**Next job for Gemini: %s.** Print its brief with `%s`. Do only this job, then stop. A read is done '
                  'in a new chat, never by the chat that wrote or fixed the section.' % job, '']
    if st == 'blocked':
        lines.append('Waits for the layer above to turn green.')
    elif st == 'queued':
        lines.append('Waits for the grade below in this family of courses to finish this layer first (work goes '
                     'serially up through the grades).')
    elif st == 'final read':
        lines.append('Every contributor read here passed. It waits for the trusted final read (CONTRIBUTING.md, '
                     '"Course chain work"); nothing to do on this issue until then.')
    pilot = pilot_pending(course, k, cache) if st == 'open' and kit_brief(course, k) else None
    if st == 'open' and outside_ok(course, k, st, cache):
        lines += ['Take it by CONTRIBUTING.md, "Taking an issue" and "Course chain work".', ''] if job else [
                  '**Outside work.** Take it by CONTRIBUTING.md, "Taking an issue" and "Course chain work". The brief '
                  'prints with `%s` (one unit or a few of this course).' % kit_brief(course, k), '']
    elif pilot and pilot[0] == course:
        lines += ['**Pilot.** This course proves the kit\'s %s brief for its subjects%s; the lead runs it, and the '
                  'layer opens to outside work in the other courses once it is green.'
                  % (name.lower(), ' (#%s)' % pilot[1] if pilot[1] else ''), '']
    elif pilot:
        lines += ['**Pilot first.** This layer opens to outside work once the pilot course, %s%s, has finished it '
                  '(green) and the brief has taken its lessons.' % (pilot[0], ' (#%s)' % pilot[1] if pilot[1] else ''), '']
    elif st == 'open':
        lines += ['**No outside brief for this layer yet,** so the lead does it, or the kit gets a template for it '
                  '(scripts/kit.py).', '']
    if st == 'open':
        lines.append('Next reads (`scripts/chain.py queue` lists them for every course):')
        nx = [next_line(n) for n, s, _ in ns if s == 'open']
        lines += ['- `%s`' % x for x in dict.fromkeys(x for x in nx if x)][:30] or ['- (nothing written yet to read)']
        fails = [(n, r) for n, s, _ in ns if s == 'open' for r in [stamp.latest().get(n)]
                 if r and stamp.is_final(r) and r.get('result') == 'fail']
        if fails:
            lines += ['', 'The final read failed here. Fix what its report finds, then your own read must pass again '
                      'before the next final read:']
            lines += ['- `%s`: [%s](https://github.com/%s/blob/main/%s)' % (n, r['report'].rsplit('/', 1)[-1], REPO,
                                                                            r['report'])
                      for n, r in fails[:30]]
    if st in ('open', 'final read', 'queued'):
        lines += ['', '### Files in scope', '']
        lines += ['- `%s`' % g.format(c=course) for g in
                  (SCOPE_ARTS.get(k) if _kit_subject(course) == 'arts' and k in SCOPE_ARTS else SCOPE[k]) + RECORDS]
        lines += ['', 'The gate\'s "Outside scope" step fails an `outside/` pull request that touches any other file.']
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
    cache = {}
    for c in chain_courses():
        title = meta[c]['title']
        ln = issue_layers(c, cache)
        live = any(x[2] in ('open', 'final read') for x in ln)
        want = [('%s:course' % c, 'Course chain: %s' % title, _body(c, title, ln),
                 'green' if all(x[2] == 'green' for x in ln) else 'open' if live else 'queued', [])]
        for row in ln:
            want.append(('%s:%s' % (c, row[0]), '%s: %s' % (title, row[1].lower()), _body(c, title, ln, row, cache), row[2],
                         row[3]))
        made = {}
        for key, ttl, body, st, ns in want:
            labels = issue_labels(c, key.split(':')[1], st, ns, cache)
            i = have.get(key)
            lazy = not live if key.endswith(':course') else st in ('blocked', 'queued', 'green')
            if not i and lazy:
                continue                 # issues are made lazily: only when the course or the layer becomes workable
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
        top = have.get('%s:course' % c) or made.get('%s:course' % c)
        if apply and top:
            linked = {x['id'] for x in _gh('repos/%s/issues/%d/sub_issues?per_page=100' % (REPO, top['number']))}
            prev = None
            for k, _ in LAYER_NAMES:
                key = '%s:%s' % (c, k)
                i = have.get(key) or made.get(key)
                if not i:
                    continue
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
            'id,title,subject,grade,core,catalog_id,catalog_key,rows,term,weeks,pins,legacy_plan_id,status,strand,offer\n'
            'demo-k-2,"Demo, K to 2",arts,k-2,,x,x,placed:demo-k-2,year,,,,active,mu,\n'
            'demo-grade-3,Demo 3,arts,3,,x,x,,year,,,,active,mu,\n'
            'demo-hs,Demo high school,arts,9-12,,x,x,,fall,,,,active,mu,\n'
            'demo-extra,Demo set,arts,k-2,,x,x,,year,,,,active,va|ma,optional\n', encoding='utf-8')
        (R / 'data' / 'progressions' / 'arts.csv').write_text('strand,grade,skill_id,notes\n', encoding='utf-8')
        with at_root(t):                       # new courses, no rows and no frame yet: open at the top, nothing to read
            assert prog_node('demo-grade-3') == 'prog:arts-and-music:mu' and tree('demo-grade-3')[1][0] == 'frame:demo-grade-3'
            assert queue() == [] and chain_state('frame:demo-grade-3') == 'blocked'
            assert family('demo-k-2') == family('demo-grade-3') == 'arts:mu' and family('demo-hs') == 'arts:demo-hs'
            assert family('demo-extra') == 'arts:demo-extra' and grade_rank('demo-k-2') < grade_rank('demo-grade-3')
            two = prog_node('demo-extra')          # a course of two strands waits for both
            assert two == 'prog:arts-and-music:va+ma' and is_band(two) and in_chain(two)
            assert members(two) == ['prog:arts-and-music:va', 'prog:arts-and-music:ma']
            # the lock: a joined node counts as read only when every strand in it has its own filed final read
            va, ma = members(two)
            assert _covered(two, {va, ma}) and not _covered(two, {va}) and not _covered(two, {two})
            assert _covered(va, {va}) and not _covered(va, {ma, two})
            assert not in_chain('prog:arts-and-music:K-2:mu')          # a retired slice node stays history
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
            assert pn == 'prog:arts-and-music:mu', pn
            assert stamp.files_of(pn) == ['data/progressions/arts.csv#strand=mu']
            assert stamp.files_of('ss:demo-k-2')[1] == stamp.days_spec('demo-k-2')
            assert stamp.files_of('section:demo-k-2:1.1') == ['docs/courses/demo-k-2/u01-1.md',
                                                               'courses/demo-k-2/u01-1/card.md']
            assert parent_of('day:demo-k-2:1') == 'section:demo-k-2:1.1' and parent_of('day:demo-k-2:3') == 'ss:demo-k-2'
            assert chain_state(pn) == 'open' and chain_state('frame:demo-k-2') == 'blocked'
            assert queue() == ['prog arts-and-music mu', 'prog arts-and-music va'], queue()   # no media row yet
            assert stamp.line_nodes('prog arts-and-music mu')[0] == [pn]
            stamp.add(pn, 'docs/reviews/r.md', 'contributor')                    # a contributor's read: ready, not green
            reset()
            assert chain_state(pn) == 'ready' and chain_state('frame:demo-k-2') == 'blocked'
            assert queue() == ['prog arts-and-music va'] and queue(final=True) == ['prog arts-and-music mu']
            assert stamp._letter(pn) == 'q'
            assert carry(pn, 'test')[0] and green(pn) and not carry(pn, 'again')[0]
            for n in (pn, 'frame:demo-k-2', 'ss:demo-k-2', 'unit:demo-k-2:1', 'section:demo-k-2:1.1', 'day:demo-k-2:1'):
                stamp.add(n, 'docs/reviews/r.md', 'tester', trust='final')
                reset()
            assert green('day:demo-k-2:1') and chain_state('day:demo-k-2:2') == 'open'
            assert stamp._letter(pn) == 'd'
            # a day writer fills the shows trace column: the scope (and the chain under it) stays green
            dcsv = R / 'data' / 'plans' / 'demo-k-2' / 'days.csv'
            keep_days = dcsv.read_text(encoding='utf-8')
            dcsv.write_text('day,stretch,unit,shows\n1,1,1.1,sing = s01-X1\n2,1,1.1,\n3,C,,\n', encoding='utf-8')
            reset()
            assert green('ss:demo-k-2') and green('day:demo-k-2:1')
            dcsv.write_text('day,stretch,unit,shows\n1,2,1.1,sing = s01-X1\n2,1,1.1,\n3,C,,\n', encoding='utf-8')
            reset()
            assert not green('ss:demo-k-2')                                    # a scope column still counts
            dcsv.write_text(keep_days, encoding='utf-8')
            reset()
            assert green('day:demo-k-2:1')
            # a scope stamped over the whole days.csv (before 2026-12-13): a shows-only change re-greens mechanically
            old_fs = ['docs/courses/demo-k-2/scope-and-sequence.md', 'data/plans/demo-k-2/days.csv']
            stamp.add('ss:demo-k-2', 'docs/reviews/r.md', 'tester', files=old_fs, kind='mechanical', trust='final')
            reset()
            assert same_text('a@1; b@2', 'b@2; a@1') and not same_text('', '') and not same_text('a@1', '')
            assert not same_text('a@1; b@2', 'b@2') and not same_text('a@1; b@2', 'a@2; b@1')
            a0 = latest_anchor('ss:demo-k-2')
            dcsv.write_text('day,stretch,unit,shows\n1,1,1.1,sing = s01-X1\n2,1,1.1,\n3,C,,\n', encoding='utf-8')
            subprocess.run(g + ['commit', '-qam', 'shows'], check=True)
            reset()
            assert stamp.state('ss:demo-k-2') == 'changed' and regreen('ss:demo-k-2')[0]
            reset()
            assert green('ss:demo-k-2') and latest_anchor('ss:demo-k-2') == a0 and green('day:demo-k-2:1')
            assert stamp.latest()['ss:demo-k-2']['files'].endswith(stamp.days_spec('demo-k-2'))
            dcsv.write_text(keep_days, encoding='utf-8')
            subprocess.run(g + ['commit', '-qam', 'unshows'], check=True)
            reset()
            # a scope held under the old spelling (only shows left out) is re-spelled with no read; then a unit's data
            # job adding written-day columns leaves it green (2026-12-15)
            stamp.add('ss:demo-k-2', 'docs/reviews/r.md', 'tester', kind='mechanical', trust='final',
                      files=[old_fs[0], 'data/plans/demo-k-2/days.csv#-shows'])
            reset()
            assert stamp.state('ss:demo-k-2') == 'held' and regreen('ss:demo-k-2')[0]
            reset()
            assert stamp.latest()['ss:demo-k-2']['files'].endswith(stamp.days_spec('demo-k-2'))
            dcsv.write_text(keep_days.replace('day,stretch,unit', 'day,stretch,unit,opens_min', 1), encoding='utf-8')
            reset()
            assert green('ss:demo-k-2')
            dcsv.write_text(keep_days, encoding='utf-8')
            reset()
            # a course of two strands: its frame opens only when both strands are green
            stamp.add('prog:arts-and-music:va', 'docs/reviews/r.md', 'tester', trust='final')
            reset()
            assert chain_state('frame:demo-extra') == 'blocked' and not green(prog_node('demo-extra'))
            # a va row changes: the music strand does not move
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
            assert older('demo-k-2') == [], older('demo-k-2')
            # a sign-off moves only the version line: re-greened as status, never as a text change
            assert _no_version('---\nversion: draft 1\n---\nA\n') == _no_version('---\nversion: draft 1, signed off 2026-12-16\n---\nA\n')
            assert _no_version('---\nversion: x\n---\nA\n') != _no_version('---\nversion: x\n---\nB\n')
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
            try:
                stamp.accept(str(rep), 'tester', final=True)
                raise AssertionError('a final read with no contributor read before it was accepted')
            except SystemExit:
                pass
            stamp.accept(str(rep), 'contributor')                                 # a full read: the anchor moves
            reset()
            assert [x[:2] for x in older('demo-k-2')] == [('section:demo-k-2:1.1', 'unit:demo-k-2:1')], older('demo-k-2')
            assert _unfh('a.csv#1@x | a.csv#2@y; b@z') == {'a.csv#1': 'x', 'a.csv#2': 'y', 'b': 'z'}
            reset()
            assert chain_state('unit:demo-k-2:1') == 'ready' and chain_state('section:demo-k-2:1.1') == 'blocked'
            assert [x[2] for x in layers('demo-k-2')][3] == 'final read'
            stamp.accept(str(rep), 'tester', final=True)                          # the trusted final read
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
            assert [x[2] for x in issue_layers('demo-k-2')] == ['green'] * 4 + ['open', 'blocked']
            assert sorted(issues(apply=False)) == sorted(
                ['create demo-k-2:course (open)', 'create demo-k-2:section (open)', 'create demo-grade-3:course (open)',
                 'create demo-grade-3:frame (open)', 'create demo-hs:course (open)', 'create demo-hs:frame (open)',
                 'create demo-extra:course (open)', 'create demo-extra:prog (open)']), issues(apply=False)
            # trusted final reads: a final pass row needs a trusted commit; a contributor row or a re-green does not
            yes, no = (lambda sha: (True, '')), (lambda sha: (False, 'a contributor'))
            assert trust_check(base, trusted=no) == []                          # this PR added no stamp row
            stamp.add('section:demo-k-2:1.1', 'docs/reviews/r.md', 'contributor')
            subprocess.run(g + ['commit', '-qam', 'contributor read'], check=True)
            assert trust_check(base, trusted=no) == []
            stamp.add('section:demo-k-2:1.1', 'docs/reviews/r.md', 'Claude', trust='final')
            subprocess.run(g + ['commit', '-qam', 'final read'], check=True)
            assert trust_check(base, trusted=yes) == []
            assert len(trust_check(base, trusted=no)) == 1
            subprocess.run(g + ['reset', '-q', '--hard', 'HEAD~1'], check=True)
            reset()
            (R / 'docs/courses/demo-k-2/frame.md').write_text('frame, with a typo fixd\n', encoding='utf-8')
            subprocess.run(g + ['commit', '-qam', 'frame'], check=True)
            (R / 'docs/courses/demo-k-2/frame.md').write_text('frame, with a typo fixed\n', encoding='utf-8')
            subprocess.run(g + ['commit', '-qam', 'frame typo'], check=True)
            b2 = _git('rev-parse', 'HEAD').decode().strip()
            reset()
            stamp.add('frame:demo-k-2', 'docs/reviews/r.md', 'tester', trust='final')
            subprocess.run(g + ['commit', '-qam', 'final read of the frame'], check=True)
            reset()
            (R / 'docs/courses/demo-k-2/frame.md').write_text('frame, with a typo fixed.\n', encoding='utf-8')
            subprocess.run(g + ['commit', '-qam', 'punctuation'], check=True)
            b3 = _git('rev-parse', 'HEAD').decode().strip()
            reset()
            assert regreen('frame:demo-k-2')[0] and green('frame:demo-k-2')    # the re-green carries trust=final
            subprocess.run(g + ['commit', '-qam', 'regreen'], check=True)
            assert trust_check(b3, trusted=no) == [], trust_check(b3, trusted=no)
            assert len(trust_check(b2, trusted=no)) == 1                       # the final read itself still needs trust
            rows_ = (R / 'data/plans/stamps.csv').read_text(encoding='utf-8').splitlines(True)
            (R / 'data/plans/stamps.csv').write_text(''.join(rows_[:2] + rows_[3:]), encoding='utf-8')
            subprocess.run(g + ['commit', '-qam', 'drop a row'], check=True)
            assert any('append-only' in x for x in trust_check(b3, trusted=yes))
            # stamps.d (2026-12-10): a final row in its own file is judged by the commit that added that file
            b4 = _git('rev-parse', 'HEAD').decode().strip()
            lines_ = (R / 'data/plans/stamps.csv').read_text(encoding='utf-8').splitlines(True)
            fin = [x for x in lines_[1:] if x.rstrip('\n').endswith(',final')]
            assert fin
            (R / 'data/plans/stamps.d').mkdir()
            (R / 'data/plans/stamps.d/20261210T000000000000Z-aaaaaa.csv').write_text(lines_[0] + fin[0].replace(
                'docs/reviews/', 'docs/reviews/./'), encoding='utf-8')
            subprocess.run(g + ['add', '-A'], check=True)
            subprocess.run(g + ['commit', '-qm', 'a final read in stamps.d'], check=True)
            assert len(trust_check(b4, trusted=no)) == 1 and trust_check(b4, trusted=yes) == []
            b5 = _git('rev-parse', 'HEAD').decode().strip()
            subprocess.run(g + ['rm', '-q', 'data/plans/stamps.d/20261210T000000000000Z-aaaaaa.csv'], check=True)
            subprocess.run(g + ['commit', '-qm', 'drop the stamps.d file'], check=True)
            assert any('append-only' in x for x in trust_check(b5, trusted=yes))
    band_self_test()
    print('chain self-test: ok')


def band_self_test():
    """A subject outside arts once switched on: a course over two grades hangs from a band node of grade nodes."""
    import tempfile
    global ON
    import chain as mod                  # stamp.py imports chain; run as a script, this file is __main__
    keep = ON
    ON = mod.ON = keep | {'sel'}
    try:
        with tempfile.TemporaryDirectory() as t:
            R = Path(t)
            for d in ('data/plans/demo-sel', 'data/progressions', 'docs/courses/demo-sel', 'docs/reviews'):
                (R / d).mkdir(parents=True)
            (R / 'docs/reviews/r.md').write_text('ok\n', encoding='utf-8')
            (R / 'data/plans/course-list.csv').write_text(
                'id,title,subject,grade,core,catalog_id,catalog_key,rows,term,weeks,pins,legacy_plan_id,status\n'
                'demo-sel,"Demo SEL",sel,k-1,,x,x,grade:K|1,year,,,,active\n'
                'demo-math,"Demo math",math,1,,x,x,grade:1,year,,,,active\n', encoding='utf-8')
            (R / 'data/progressions/sel.csv').write_text('strand,grade,skill_id\nsa,K,a\nsa,1,b\nsa,2,c\n',
                                                         encoding='utf-8')
            (R / 'data/plans/demo-sel/days.csv').write_text('day,stretch,unit\n1,1,1.1\n', encoding='utf-8')
            (R / 'docs/courses/demo-sel/frame.md').write_text('frame\n', encoding='utf-8')
            with at_root(t):
                pn = prog_node('demo-sel')
                assert pn == 'prog:social-and-emotional-learning:K-1' and is_band(pn), pn
                assert members(pn) == ['prog:social-and-emotional-learning:K', 'prog:social-and-emotional-learning:1']
                assert in_chain('prog:social-and-emotional-learning:K') and not in_chain('prog:math:1')
                assert not is_chain('demo-math') and chain_courses() == ['demo-sel']
                assert queue() == ['prog social-and-emotional-learning K', 'prog social-and-emotional-learning 1']
                stamp.add(members(pn)[0], 'docs/reviews/r.md', 'contributor')
                reset()
                assert chain_state(pn) == 'open' and chain_state('frame:demo-sel') == 'blocked'
                stamp.add(members(pn)[1], 'docs/reviews/r.md', 'contributor')
                reset()
                assert chain_state(pn) == 'ready' and not green(pn)
                assert carry(pn, 'test')[0] and green(pn) and chain_state('frame:demo-sel') == 'open'
                stamp.add('frame:demo-sel', 'docs/reviews/r.md', 'Claude', trust='final')
                reset()
                assert green('frame:demo-sel') and recorded_parent('frame:demo-sel') == latest_anchor(pn)
                (R / 'data/progressions/sel.csv').write_text('strand,grade,skill_id\nsa,K,a\nsa,1,b2\nsa,2,c\n',
                                                             encoding='utf-8')
                reset()
                assert not green(pn) and chain_state('frame:demo-sel') == 'blocked'
                # outside the chains (math is off): a small-change read of a course node, with its parent's diff
                (R / 'data/progressions/math.csv').write_text('strand,grade,skill_id,notes\nn,1,m1,count\n',
                                                              encoding='utf-8')
                (R / 'docs/courses/demo-math').mkdir(parents=True)
                fr = R / 'docs/courses/demo-math/frame.md'
                fr.write_text(' '.join('word%d' % i for i in range(40)) + '\n', encoding='utf-8')
                g = ['git', '-C', t, '-c', 'user.name=t', '-c', 'user.email=t@t']
                subprocess.run(['git', 'init', '-q', t], check=True)
                subprocess.run(g + ['add', '-A'], check=True)
                subprocess.run(g + ['commit', '-qm', 'math'], check=True)
                assert tracked('frame:demo-math') and not tracked('prog:math:1') and not in_chain('frame:demo-math')
                stamp.add('frame:demo-math', 'docs/reviews/r.md', 'Claude')
                assert recorded_parent('frame:demo-math').startswith('data/progressions/math.csv#')
                fr.write_text(fr.read_text(encoding='utf-8').replace('word3 ', 'wordthree '), encoding='utf-8')
                (R / 'data/progressions/math.csv').write_text('strand,grade,skill_id,notes\nn,1,m1,count to 20\n',
                                                              encoding='utf-8')
                reset()
                info = delta_info('frame:demo-math')
                assert 'wordthree' in info['diff'] and 'count to 20' in info['parent_diff'], info
                assert 'not on record' not in info['brief']
    finally:
        ON = mod.ON = keep
        reset()
        _metas.clear()


def main(a):
    if a == ['--self-test']:
        return self_test()
    ap = argparse.ArgumentParser(prog='chain.py')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('status')
    p.add_argument('course', nargs='?')
    p.add_argument('--all', action='store_true', help='list every node, not only the open ones')
    p = sub.add_parser('queue')
    p.add_argument('--final', action='store_true', help='the trusted final reads that are ready')
    p = sub.add_parser('regreen')
    p.add_argument('node')
    p.add_argument('--dry-run', action='store_true')
    p = sub.add_parser('lock')
    p.add_argument('--base', required=True)
    p.add_argument('--report-only', action='store_true', help='print what the lock refuses but exit 0 (override)')
    p = sub.add_parser('trust')
    p.add_argument('--base', required=True)
    p = sub.add_parser('carry')
    p.add_argument('nodes', nargs='*')
    p.add_argument('--why', required=True)
    p.add_argument('--codex', action='store_true', help='a side subject\'s Codex pass counts as final (marked kind codex)')
    p.add_argument('--course', help='with --codex: every ready node of this side-subject course, top down')
    p = sub.add_parser('older', help='held nodes whose parent changed after they were read')
    p.add_argument('course')
    p = sub.add_parser('issues')
    p.add_argument('--apply', action='store_true')
    o = ap.parse_args(a)
    if o.cmd == 'status':
        for c in [o.course] if o.course else chain_courses():
            print(c)
            for k, title, st, ns in layers(c):
                g = sum(1 for x in ns if x[1] == 'green')
                print('  %-20s %-10s %d of %d green' % (title, st, g, len(ns)))
                for n, s, own in ns:
                    if o.all or s in ('open', 'ready'):
                        print('    %-50s %-8s %s' % (n, s, own))
    elif o.cmd == 'queue':
        print('\n'.join(queue(final=o.final)))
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
    elif o.cmd == 'trust':
        if not _git('rev-parse', '-q', '--verify', o.base + '^{commit}').strip():
            print('trusted final reads: base %s is not a commit here; skipped' % o.base)
            return 0
        bad = trust_check(o.base)
        for b in bad:
            print('trusted final reads: %s' % b)
        print('trusted final reads: %d problems' % len(bad))
        return 1 if bad else 0
    elif o.cmd == 'carry':
        if o.course:
            if not o.codex:
                sys.exit('chain carry: --course needs --codex')
            for n, w in carry_course(o.course, o.why):
                print('%s: %s' % (n, w))
        for n in o.nodes:
            print('%s: %s' % (n, carry(n, o.why, o.codex)[1]))
    elif o.cmd == 'older':
        got = older(o.course)
        for n, p, fs in got:
            print('%-55s %s' % (n, 'read against a parent not on record' if fs is None else
                                '%s moved since: %s' % (p, ', '.join(fs))))
        print('chain older %s: %d held node(s) read against an older parent' % (o.course, sum(1 for x in got if x[2])))
    elif o.cmd == 'issues':
        for x in issues(apply=o.apply):
            print(x)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]) or 0)
