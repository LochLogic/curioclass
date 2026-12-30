r"""Delta re-reads (2026-12-03, Lemay): after a fix merges, a progression slice is re-read on what changed, not in full.

rereads.py records a base commit for each queued re-read (delta-base.txt, "<line> | <commit>", the parent of the
first fix merged since the last read). night_reads.py asks plan() for the delta before a `prog` read:

- What the reader gets: the rows of the slice that changed since the base (old and new), the earlier report's findings
  (to judge again under the current rubric), and one hop: the rows the changed rows assume or hand on to, and the rows
  that assume or hand on to a changed row, in any grade. That hop is where a fix's ripple lands.
- Full read instead when there is no earlier report, no base, or the change is over DRIFT_CAP of the slice's words
  (the same 15% cap as the Arts and Music chain, scripts/chain.py).
- The reader ends with RIPPLE: none or RIPPLE: yes (naming the rows or pages below that the change moves). A delta
  PASS records a pass like a full one; the Claude final read is always a full read, so a delta never turns a layer
  green on its own.
Writes only under _scratch\codex-night\.
"""
import csv
import difflib
import io
import re
import subprocess
from pathlib import Path

ROOT = Path.cwd()
HERE = ROOT / '_scratch' / 'codex-night'
DRIFT_CAP = 0.15
BASES = 'delta-base.txt'


def norm(line):
    return ' '.join(line.split())


def _lines(name):
    f = HERE / name
    return f.read_text(encoding='utf-8-sig').splitlines() if f.exists() else []


def bases():
    out = {}
    for ln in _lines(BASES):
        if ' | ' in ln:
            k, v = ln.split(' | ', 1)
            out[norm(k)] = v.strip()
    return out


def set_base(line, merge_sha):
    """Keep the earliest base: the parent of the first fix merged since the line was last read."""
    if norm(line) in bases():
        return
    p = subprocess.run(['git', 'rev-parse', merge_sha + '^1'], cwd=ROOT, capture_output=True, text=True)
    if p.returncode == 0:
        with open(HERE / BASES, 'a', encoding='utf-8') as f:
            f.write('%s | %s\n' % (norm(line), p.stdout.strip()))


def clear_base(line):
    keep = [ln for ln in _lines(BASES) if ' | ' in ln and norm(ln.split(' | ', 1)[0]) != norm(line)]
    (HERE / BASES).write_text(''.join(k + '\n' for k in keep), encoding='utf-8')


def _csv(text):
    return list(csv.reader(io.StringIO(text.replace('\r\n', '\n').lstrip('\ufeff'))))


def _at(rev, path):
    p = subprocess.run(['git', 'show', '%s:%s' % (rev, path)], cwd=ROOT, capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    return p.stdout if p.returncode == 0 else ''


def _words(row):
    return re.findall(r'\w+', ' '.join(row).lower())


def _ids(cell):
    return {x.strip().lstrip('~') for x in re.split(r'[;,]', cell or '') if x.strip()}


def earlier_report(reports, line, skip_tag=None):
    """The newest earlier progression report for this line with STATUS: FAIL, or None."""
    want = norm(line)
    best = None
    for rep in reports.glob('v*-prog-*.md'):
        if '.spoiled' in rep.name or (skip_tag and rep.name.startswith(skip_tag + '-')):
            continue
        text = rep.read_text(encoding='utf-8-sig', errors='replace')
        m = re.search(r'^Line:\s*(.+)$', text, re.M)
        if not m or norm(m.group(1).replace('`', '')) != want:
            continue
        if not text.lstrip('\ufeff \t\r\n')[:200].upper().replace('*', '').startswith('STATUS: FAIL'):
            continue
        if best is None or rep.stat().st_mtime > best.stat().st_mtime:
            best = rep
    return best


def plan(line, files, reports, skip_tag=None):
    """The delta for a `prog` line, or (None, reason) when it must be a full read."""
    base = bases().get(norm(line))
    if not base:
        return None, 'no base commit'
    prev = earlier_report(reports, line, skip_tag)
    if prev is None:
        return None, 'no earlier FAIL report'
    changed, total, changed_words, ids = [], 0, 0, set()
    whole_new, whole_old = {}, {}
    for rel in files:
        path, _, grade = rel.partition('#')
        new, old = _csv((ROOT / path).read_text(encoding='utf-8-sig')), _csv(_at(base, path))
        if not new:
            continue
        head = new[0]
        if 'skill_id' not in head or 'grade' not in head:
            return None, 'unexpected columns in %s' % path
        col, _, val = grade.rpartition('=')           # x.csv#5 is a grade; arts.csv#strand=mu is a whole strand
        col, grade = col or 'grade', val
        if col not in head:
            return None, 'unexpected columns in %s' % path
        si, gi = head.index('skill_id'), head.index(col)
        for r in new[1:]:
            if len(r) > si:
                whole_new[r[si]] = (path, head, r)
        oh = old[0] if old else head
        if old and 'skill_id' in oh:
            for r in old[1:]:
                if len(r) > oh.index('skill_id'):
                    whole_old[r[oh.index('skill_id')]] = (path, oh, r)
        mine = [r for r in new[1:] if len(r) > gi and r[gi].strip() == grade]
        olds = {r[oh.index('skill_id')]: r for r in old[1:] if col in oh and len(r) > oh.index(col)
                and r[oh.index(col)].strip() == grade} if old else {}
        total += sum(len(_words(r)) for r in mine)
        for r in mine:
            o = olds.pop(r[si], None)
            if o != r:
                ow, nw = _words(o or []), _words(r)
                sm = difflib.SequenceMatcher(None, ow, nw, autojunk=False)
                changed_words += sum(max(i2 - i1, j2 - j1) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal')
                changed.append((path, head, o, r))
                ids.add(r[si])
        for sid, o in olds.items():                      # removed rows
            changed.append((path, oh, o, None))
            changed_words += len(_words(o))
            ids.add(sid)
    share = changed_words / max(total, 1)
    if share > DRIFT_CAP:
        return None, 'change is %.0f%% of the slice (cap %.0f%%)' % (100 * share, 100 * DRIFT_CAP)
    hop = set()
    for sid in ids:
        for src in (whole_new, whole_old):
            if sid in src:
                _, h, r = src[sid]
                for col in ('assumes', 'hands_on'):
                    if col in h and len(r) > h.index(col):
                        hop |= _ids(r[h.index(col)])
    for sid, (_, h, r) in whole_new.items():
        for col in ('assumes', 'hands_on'):
            if col in h and len(r) > h.index(col) and _ids(r[h.index(col)]) & ids:
                hop.add(sid)
    hop -= ids
    out = io.StringIO()
    w = csv.writer(out, lineterminator='\n')
    for path, h, o, r in changed:
        out.write('%s, skill %s:\n' % (path, (r or o)[h.index('skill_id')]))
        out.write('  before: '); w.writerow(o) if o else out.write('(new row)\n')
        out.write('  now:    '); w.writerow(r) if r else out.write('(row removed)\n')
    hops = io.StringIO()
    hw = csv.writer(hops, lineterminator='\n')
    for sid in sorted(hop):
        if sid in whole_new:
            path, h, r = whole_new[sid]
            hops.write('%s: ' % path); hw.writerow(r)
    findings = prev.read_text(encoding='utf-8-sig', errors='replace')
    findings = re.sub(r'<!-- (read|context)-hashes .*?-->', '', findings, flags=re.S).strip()
    return {'base': base, 'prev': prev.name, 'share': share, 'changed': out.getvalue() or '(no row of this slice '
            'changed; the fixes changed other files)\n', 'hop': hops.getvalue() or '(none)\n',
            'findings': findings, 'n_changed': len(changed), 'n_hop': len(hop)}, ''
