r"""Claude final-read first-pass rate: how often Claude's closing read of a node passes the first time.

    python -X utf8 scripts/firstpass.py [--since YYYY-MM-DD] [--before YYYY-MM-DD] [--full] [--layers] [--json]

Lemay, 2026-12-20: Codex contributor reads with fix rounds run before Claude's final read (codex_lane.py,
CURIO_FIX_ROUNDS and READS_ONLY) so that each Claude read goes further; this is the measure of it. Read from
data/plans/stamps.csv and stamps.d/ (stamp.live_rows, merge replays left out).

A Claude closing read is a stamp row that is a trusted final (trust 'final'), or, in a course outside the chains, a row
whose reader starts with "Claude" and is not a contributor read or a fix pass ("final-read fix pass", "fix-pass"). Rows
carried over or re-greened by script (kind carried or mechanical) are not reads. A fix pass and a contributor read are
never counted, so Claude's FAIL, its fix pass and its re-check are one episode.

Two rates. "stamped" is the share of episodes whose first read was filed PASS. "clean" also counts a first PASS
whose report lists a FIRM finding (a findings-table row marked FIRM) as not first-pass: outside the chains a final
reader fixes its FIRMs in place and files PASS (docs/pipeline/FINAL-READS.md), so only the report shows the read found
hard faults. In the chains a FAIL is filed --final first, so both rates agree there. "clean" is the one to compare.

An episode is one node's run of closing reads from the first one on new text to its first PASS: it starts at a closing
read when the node has no open episode, and ends at the first closing PASS. It passed first time when its first read
passed. A node read again later (its text changed, a delta re-green) starts a new episode. --since and --before
(YYYY-MM-DD, before is exclusive) keep the episodes that start in that window; --full counts only full reads (kind not
delta) as episode starts, so delta re-greens are left out. Episodes still open (a FAIL, no PASS yet) count as not
first-pass. Rows by subject (course-list.csv; a progression node by its slug) and, with --layers, by layer.
"""
import argparse
import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import stamp  # noqa: E402
import chain  # noqa: E402

NOT_FINAL = ('contributor', 'fix pass', 'fix-pass')
FIRM_ROW = re.compile(r'^\s*\|[^\n]*\|\s*\**\s*FIRM\s*\**\s*\|', re.M | re.I)
_firm = {}


def has_firm(rel):
    """True when a filed report lists a FIRM finding in a findings table."""
    if rel not in _firm:
        f = ROOT / rel
        _firm[rel] = bool(rel) and f.is_file() and bool(FIRM_ROW.search(f.read_text(encoding='utf-8', errors='replace')))
    return _firm[rel]


def subjects():
    f = ROOT / 'data' / 'plans' / 'course-list.csv'
    with io.open(f, encoding='utf-8-sig', newline='') as h:
        return {r['id']: r['subject'] for r in csv.DictReader(h)}


def closing(r):
    """True for a Claude closing read (module docstring)."""
    if (r.get('kind') or '') in ('carried', 'mechanical'):
        return False
    if (r.get('trust') or '') == 'final':
        return True
    who = (r.get('reader') or '').lower()
    if not who.startswith('claude') or any(x in who for x in NOT_FINAL):
        return False
    try:
        return not chain.in_chain(r['node'])
    except Exception:
        return True


def episodes(rows, full=False):
    """[(node, start date, first passed, closed, first clean)] in row order."""
    out, open_ = [], {}
    for r in rows:
        if not closing(r):
            continue
        n, ok = r['node'], (r.get('result') or 'pass') == 'pass'
        i = open_.get(n)
        if i is None:
            if full and (r.get('kind') or '') == 'delta':
                continue
            out.append([n, r.get('date') or '', ok, ok, ok and not has_firm(r.get('report') or '')])
            if not ok:
                open_[n] = len(out) - 1
        elif ok:
            out[i][3] = True
            del open_[n]
    return [tuple(e) for e in out]


def subject_of(node, subj):
    p = node.split(':')
    if p[0] == 'prog':
        return p[1] if len(p) > 1 else '?'
    return subj.get(p[1], '?') if len(p) > 1 else '?'


def tally(eps, key):
    out = {}
    for e in eps:
        t = out.setdefault(key(e), [0, 0, 0, 0])
        t[0] += 1
        t[1] += e[2]
        t[2] += not e[3]
        t[3] += e[4]
    return out


def main(a):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--since', default='')
    ap.add_argument('--before', default='')
    ap.add_argument('--full', action='store_true', help='full reads only (no delta re-greens)')
    ap.add_argument('--layers', action='store_true', help='also by layer')
    ap.add_argument('--json', action='store_true')
    o = ap.parse_args(a)
    subj = subjects()
    eps = [e for e in episodes(stamp.live_rows(), o.full)
           if (not o.since or e[1] >= o.since) and (not o.before or e[1] < o.before)]
    groups = {'overall': tally(eps, lambda e: 'all'), 'subject': tally(eps, lambda e: subject_of(e[0], subj))}
    if o.layers:
        groups['layer'] = tally(eps, lambda e: e[0].split(':')[0])
    if o.json:
        print(json.dumps({g: {k: dict(episodes=v[0], stamped=v[1], clean=v[3], open=v[2],
                                     clean_rate=round(v[3] / v[0], 3) if v[0] else None,
                                     stamped_rate=round(v[1] / v[0], 3) if v[0] else None)
                              for k, v in t.items()} for g, t in groups.items()}, indent=1))
        return 0
    print('Claude final-read first-pass rate%s%s%s: episodes (a node\'s closing reads up to its first pass)'
          % (' since ' + o.since if o.since else '', ' before ' + o.before if o.before else '',
             ', full reads only' if o.full else ''))
    for g, t in groups.items():
        print('\n%-28s %8s %7s %7s %7s %7s %5s' % (g, 'episodes', 'clean', 'rate', 'stamped', 'rate', 'open'))
        for k, v in sorted(t.items(), key=lambda kv: -kv[1][0]):
            print('%-28s %8d %7d %6.1f%% %7d %6.1f%% %5d' % (k, v[0], v[3], 100.0 * v[3] / v[0], v[1],
                                                            100.0 * v[1] / v[0], v[2]))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
