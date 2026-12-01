"""Report pages with pictures that may print too long. Report only: it never fails, never un-greens, never un-stamps.

    python -X utf8 scripts/page_length.py            every course with an art manifest
    python -X utf8 scripts/page_length.py <course>   one course

Why: lesson.py counts printed sides only on student pages, and only where Chrome is on the machine. A piece whose
pictures come from data/art/<course>/manifest.csv (scripts/art_manifest.py; lesson.py art_in puts each made image
in front of its description, at most 3 inches tall) is never side-counted, so a picture-heavy piece can run long
with no gate line (owner asked for a report-only count, 2026-12-01).

How it measures: an estimate, the same whether or not the images exist yet. Each picture row is 3.4 inches (the
3-inch image plus its description); the rest of the piece is its words at 12 words a line, 0.2 inches a line; a
letter page holds 9.5 inches. A piece estimated at more than two sides is listed as "long", worst first. The line
never says FAIL, so the gate shows it as a note and it never blocks.
"""
import csv
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PIC_IN, LINE_IN, WORDS_LINE, PAGE_IN, MAX_SIDES = 3.4, 0.2, 12, 9.5, 2


def manifests(course=None):
    base = ROOT / 'data' / 'art'
    if course:
        m = base / course / 'manifest.csv'
        return [m] if m.exists() else []
    return sorted(base.glob('*/manifest.csv')) if base.exists() else []


def estimate(piece, rows):
    p = ROOT / piece
    text = p.read_text(encoding='utf-8') if p.exists() else ''
    for r in rows:
        text = text.replace(r['description'], '')
    text = re.sub(r'^---.*?^---\s*', '', text, flags=re.S | re.M)   # the piece header
    words = len(re.findall(r'\w+', text))
    inches = len(rows) * PIC_IN + math.ceil(words / WORDS_LINE) * LINE_IN
    return math.ceil(inches / PAGE_IN) or 1, len(rows), words, p.exists()


def report(course=None):
    out = []
    for m in manifests(course):
        by = defaultdict(list)
        for r in csv.DictReader(open(m, encoding='utf-8')):
            by[r['piece']].append(r)
        rows = sorted(((estimate(pc, rs), pc) for pc, rs in by.items()), key=lambda x: (-x[0][0], -x[0][1], x[1]))
        long_ = [x for x in rows if x[0][0] > MAX_SIDES]
        out.append('page-length %s: %d piece(s) with pictures, %d estimated over %d sides (report only)'
                   % (m.parent.name, len(rows), len(long_), MAX_SIDES))
        for (sides, pics, words, there), pc in long_:
            out.append('  long %s: about %d sides (%d pictures, %d words)%s'
                       % (pc, sides, pics, words, '' if there else ', piece file missing'))
    if not out:
        out.append('page-length: no art manifests yet (data/art/<course>/manifest.csv)')
    return out


def self_test():
    s, n, w, there = estimate('no/such/piece.md', [{'description': 'x'}] * 6)
    assert (s, n, w, there) == (3, 6, 0, False), (s, n, w, there)
    assert estimate('no/such/piece.md', [{'description': 'x'}] * 2)[0] == 1
    print('page_length self-test: ok')


if __name__ == '__main__':
    if '--self-test' in sys.argv:
        self_test()
    else:
        a = [x for x in sys.argv[1:] if not x.startswith('-')]
        print('\n'.join(report(a[0] if a else None)))
    sys.exit(0)   # report only: never fails
