"""Picture art: list every picture a course's story pieces describe, one row per picture, for an image maker.

    python -X utf8 scripts/art_manifest.py <course>     writes data/art/<course>/manifest.csv and prints a count

A picture is a bold-labelled paragraph or list item in a `piece: story` file whose label names a card, picture,
panel, page, strip, square, scene or photograph, or is a short card id ("A.", "1a.", "Card 3b."). Spoken lines,
captions, keys and teacher notes are not pictures. Each row carries the piece's own drawing rules (its first
paragraph) so the maker keeps one style. The image goes to art/<course>/<id>.png; lesson.py shows it where the
description sits, with the description kept underneath as the fallback. Nothing here draws anything.
Owner's call, 2026-12-01: pictures may be made locally or with Codex.
"""
import csv, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PIC = re.compile(r'card|picture|panel|page|strip|square|scene|photo|drawing|mat\b|sticker|map|set\b|frame', re.I)
NOT = re.compile(r'spoken|caption|key|answer|teacher|what it|say|ask|note|use|rule|print|make|why', re.I)
LINE = re.compile(r'^(?:[-*]\s+|\d+\.\s+)?\*\*([^*]{1,60}?)\*\*\s*:?\s*(.+)$')
STYLE = ('Plain black line drawing on white, thick lines, no shading, no printed words, no brand names, '
         'child-friendly, simple enough for a kindergarten child to read at a glance.')


def pictures(p):
    text = p.read_text(encoding='utf-8')
    if not re.search(r'^piece:\s*story\s*$', text, re.M):
        return []
    body = text.split('\n---', 1)[-1] if text.startswith('---') else text
    paras = [x.strip() for x in re.split(r'\n\s*\n', re.sub(r'^# .+$', '', body, flags=re.M)) if x.strip()]
    rules = next((x for x in paras if not x.startswith(('#', '**', '-', '|'))), '')
    rows, section, take = [], '', False
    for line in body.splitlines():
        t = line.strip()
        if t.startswith('#'):
            section = t.lstrip('#').strip()
            # a heading that names one picture ("## Card 1: a sandpit pair", "## The picture") owns the paragraph under it
            take = t.startswith('## ') and bool(PIC.search(section)) and not NOT.search(section.split(':')[0])
            continue
        if not t:
            continue
        m = LINE.match(t)
        item = re.match(r'^(?:[-*]|\d+\.)\s+(.+)$', t)
        if m:
            label, desc = m.group(1).strip().rstrip('.:'), m.group(2).strip()
            if NOT.search(label.split()[0] if label else '') or re.match(r'(spoken|caption|key|answer|teacher|what|says?|ask|note)\b', label, re.I):
                continue
            if not (PIC.search(label) or len(label) <= 4 or len(label.split()) >= 2 or item):
                continue
            rows.append({'label': label, 'section': section, 'description': desc, 'rules': rules})
        elif item:
            rows.append({'label': '', 'section': section, 'description': item.group(1), 'rules': rules})
        elif take and not t.startswith(('|', '**')):
            rows.append({'label': section, 'section': section, 'description': t, 'rules': rules})
            take = False
    return rows


def kind(desc):
    """drawing: an image maker may draw it. photo: a real photograph or dated record, never generated.
    check: probably a prompt or note, not a picture; the maker skips it and says so."""
    if re.search(r'photograph|photo\b|dated record|caption for each look', desc, re.I):
        return 'photo'
    if desc.startswith(('"', '\u201c')) or len(desc.split()) < 4:
        return 'check'
    return 'drawing'


def main(course):
    out, n = [], {}
    for p in sorted((ROOT / 'courses' / course).glob('*/*.md')):
        for k, r in enumerate(pictures(p), 1):
            pid = '%s-%s-%02d' % (p.parent.name, p.stem, k)
            out.append({'id': pid, 'piece': p.relative_to(ROOT).as_posix(), 'section': r['section'],
                        'label': r['label'], 'description': r['description'],
                        'prompt': '%s %s Piece rules: %s' % (STYLE, r['description'], r['rules']),
                        'kind': kind(r['description']),
                        'file': 'art/%s/%s.png' % (course, pid), 'status': 'to make'})
            n[p.parent.name + '/' + p.stem] = k
    stories = [p for p in sorted((ROOT / 'courses' / course).glob('*/*.md'))
               if re.search(r'^piece:\s*story\s*$', p.read_text(encoding='utf-8'), re.M)]
    d = ROOT / 'data' / 'art' / course
    d.mkdir(parents=True, exist_ok=True)
    with open(d / 'manifest.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator='\n')
        w.writeheader(); w.writerows(out)
    none = [p.parent.name + '/' + p.stem for p in stories if p.parent.name + '/' + p.stem not in n]
    print('%s: %d pictures from %d of %d story pieces -> %s' % (course, len(out), len(n), len(stories),
                                                                 (d / 'manifest.csv').relative_to(ROOT)))
    for x in none:
        print('  no picture found:', x)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'science-kindergarten')
