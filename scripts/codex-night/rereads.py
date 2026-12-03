r"""Auto re-read (2026-12-03, Lemay): when a fix PR merges, its progression slice is queued again for a read, once
the PC checkout holds the merge, and never for a slice that already passed on the same text.

    python -X utf8 _scratch\codex-night\rereads.py          (from S:\CurioClass: queue what is ready, print a summary)
    python -X utf8 _scratch\codex-night\rereads.py --dry    (say what it would queue; change nothing)

fix_pool.py's sweep_merged() lists every merged fix PR in rereads-pending.txt ("<url> <x tag>  ->  <line> ; <line>").
queue_ready() turns those entries into progression-reads.txt lines (tags v<n>, so the progression pool reads them next):

- Only once this checkout holds the PR's merge commit (`git merge-base --is-ancestor`); a read of older text finds
  the same faults again. Merge commits are asked of GitHub once and kept in rereads-merged.txt.
- Never a line that passed on its current files: passed.txt keeps "<line> | <read-hashes json>" for every PASS
  (night_reads.py writes it; seed_passes() fills it from the reports on file), and a line whose files hash the same is
  skipped. A line already waiting in progression-reads.txt (no done mark) is not queued twice.
- Never Arts and Music (Gemini's subject, Lemay 2026-12-02).
- Stop rule: a line that has failed MAX_FAILS reads is not queued again; it goes to reread-flagged.txt for the lead,
  so fixes that keep failing re-reads are flagged rather than looped.
Each queued PR url goes to rereads-queued.txt, so an entry is handled once. Writes only under _scratch\codex-night\.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path.cwd()
HERE = ROOT / '_scratch' / 'codex-night'
MAX_FAILS = 3                      # the first read plus two re-reads after fixes
SKIP_SUBJECTS = ('arts-and-music', 'arts', 'music', 'dance', 'theater', 'visual-arts', 'media-arts')


def _read(name):
    f = HERE / name
    return f.read_text(encoding='utf-8-sig').splitlines() if f.exists() else []


def _append(name, text):
    with open(HERE / name, 'a', encoding='utf-8') as f:
        f.write(text.rstrip('\n') + '\n')


def norm(line):
    return ' '.join(line.split())


def pending():
    """[(url, [line, ...])] from rereads-pending.txt, in file order."""
    out = []
    for ln in _read('rereads-pending.txt'):
        if '->' not in ln or not ln.strip().startswith('http'):
            continue
        left, right = ln.split('->', 1)
        lines = [norm(x) for x in right.split(';') if x.strip() and not x.strip().startswith('#')]
        out.append((left.split()[0], lines))
    return out


def stamp_hashes(line):
    """The read-hashes `stamp.py line` gives this line on the checkout now, or None if it refuses."""
    p = subprocess.run([sys.executable, '-X', 'utf8', 'scripts/stamp.py', 'line', line], capture_output=True,
                       text=True, encoding='utf-8', cwd=ROOT)
    if p.returncode:
        return None
    return json.loads(p.stdout)['nodes']


def passes():
    """{line: [nodes json, ...]} from passed.txt."""
    out = {}
    for ln in _read('passed.txt'):
        if ' | ' in ln:
            line, h = ln.split(' | ', 1)
            out.setdefault(norm(line), []).append(h.strip())
    return out


def record_pass(line, nodes):
    """Called by night_reads.py for a PASS: the line and the hashes of the files it read."""
    h = json.dumps(nodes, sort_keys=True)
    if h not in passes().get(norm(line), []):
        _append('passed.txt', '%s | %s' % (norm(line), h))


def passed_on_current(line, have=None):
    have = passes() if have is None else have
    if norm(line) not in have:
        return False
    now = stamp_hashes(line)
    return now is not None and json.dumps(now, sort_keys=True) in have[norm(line)]


def seed_passes():
    """Fill passed.txt from progression reports on file that say STATUS: PASS (their read-hashes footer)."""
    n = 0
    for rep in sorted((HERE / 'reports').glob('v*-prog-*.md')):
        if '.spoiled' in rep.name:
            continue
        text = rep.read_text(encoding='utf-8-sig', errors='replace')
        head = text.lstrip('\ufeff \t\r\n')[:200].upper().replace('*', '')
        m = re.search(r'<!-- read-hashes (\{.*\}) -->', text)
        line = re.search(r'^Line:\s*(.+)$', text, re.M)
        if not (head.startswith('STATUS: PASS') and m):
            continue
        nodes = json.loads(m.group(1))
        text_line = norm(line.group(1)) if line else line_from_name(rep.name)
        if text_line:
            before = len(_read('passed.txt'))
            record_pass(text_line, nodes)
            n += len(_read('passed.txt')) > before
    return n


def line_from_name(name):
    """'v12-prog-science-7.md' -> 'prog science 7'; band names lose their commas, so those need the Line: header."""
    m = re.match(r'v\d+-(prog|progx)-([a-z-]+?)-([^-]+)\.md$', name)
    return '%s %s %s' % m.groups() if m else None


def fail_count(line):
    """How many reads of this line failed (failed.txt holds '<tag> <line>' per FAIL)."""
    return sum(1 for ln in _read('failed.txt') if norm(ln.split(' ', 1)[1] if ' ' in ln else '') == norm(line))


def waiting_lines():
    """Lines in progression-reads.txt with no done mark yet."""
    rows = [norm(ln) for ln in _read('progression-reads.txt') if ln.strip() and not ln.lstrip().startswith('#')]
    return {r for i, r in enumerate(rows, 1) if not (HERE / 'done' / ('v%d' % i)).exists()}


def merge_commit(url):
    for ln in _read('rereads-merged.txt'):
        p = ln.split()
        if len(p) == 2 and p[0] == url:
            return p[1]
    p = subprocess.run(['gh', 'pr', 'view', url, '--json', 'mergeCommit', '--jq', '.mergeCommit.oid'],
                       capture_output=True, text=True, encoding='utf-8', cwd=ROOT)
    sha = p.stdout.strip()
    if p.returncode or not re.fullmatch(r'[0-9a-f]{40}', sha):
        return None
    _append('rereads-merged.txt', '%s %s' % (url, sha))
    return sha


def in_checkout(sha):
    return subprocess.run(['git', 'merge-base', '--is-ancestor', sha, 'HEAD'], cwd=ROOT,
                          capture_output=True).returncode == 0


def _delta():
    import importlib.util
    spec = importlib.util.spec_from_file_location('delta', Path(__file__).with_name('delta.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def queue_ready(dry=False, log=print):
    """Queue the re-reads that are ready. Returns {'queued', 'skipped', 'flagged', 'unsynced'} (lists)."""
    done = set(_read('rereads-queued.txt'))
    res = {'queued': [], 'skipped': [], 'flagged': [], 'unsynced': []}
    have = passes()
    waiting = waiting_lines()
    for url, lines in pending():
        if url in done:
            continue
        sha = merge_commit(url)
        if sha is None or not in_checkout(sha):
            res['unsynced'].append(url)
            continue
        for line in lines:
            subj = line.split()[1] if len(line.split()) > 1 else ''
            if subj in SKIP_SUBJECTS or subj.startswith(('music-', 'dance-', 'theater-', 'visual-arts-', 'media-arts-')):
                res['skipped'].append('%s (Arts and Music)' % line)
            elif line in waiting:
                res['skipped'].append('%s (already waiting)' % line)
                if not dry:
                    _delta().set_base(line, sha)
            elif passed_on_current(line, have):
                res['skipped'].append('%s (passed on this text)' % line)
            elif fail_count(line) >= MAX_FAILS:
                res['flagged'].append(line)
                if not dry:
                    _append('reread-flagged.txt', '%s  failed %d reads; fix %s not re-read' % (line, fail_count(line), url))
            else:
                res['queued'].append(line)
                waiting.add(line)
                if not dry:
                    _delta().set_base(line, sha)
                    _append('progression-reads.txt', line)
        if not dry:
            _append('rereads-queued.txt', url)
    for k in ('queued', 'skipped', 'flagged'):
        if res[k]:
            log('rereads: %s%s: %s' % ('would be ' if dry else '', k, '; '.join(res[k])))
    if res['unsynced']:
        log('rereads: %d merged fix(es) not in this checkout yet' % len(res['unsynced']))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry', action='store_true')
    ap.add_argument('--seed', action='store_true', help='fill passed.txt from PASS reports on file first')
    a = ap.parse_args()
    if a.seed:
        print('seeded %d pass(es)' % seed_passes())
    r = queue_ready(dry=a.dry)
    print('queued %d, skipped %d, flagged %d, not synced %d'
          % (len(r['queued']), len(r['skipped']), len(r['flagged']), len(r['unsynced'])))


if __name__ == '__main__':
    main()
