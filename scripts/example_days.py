"""Twelve real lesson days, frozen, that show what publishing does to a day (job J1, docs/pipeline/shared/plan-docs/
2026-12-22-job-briefs.md).

    python -X utf8 scripts/example_days.py check      publish the frozen days and compare with the saved pages
    python -X utf8 scripts/example_days.py faults     count known publishing faults in what comes out now
    python -X utf8 scripts/example_days.py accept     save today's pages as the correct ones (read each one first)

scripts/fixtures/example-days/<name>/ holds day.md and items.csv (the rows the day names) as they stood on 2026-12-21, so
a later course edit never moves the test, and page.html, the published page. The first pages were saved **with the faults
in them**: they are the "before" picture. J1 fixes the publisher, reads the 12 new pages, runs `accept`, then adds
`check` and `faults` to the gate.
"""
import csv
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
HOME = ROOT / 'scripts' / 'fixtures' / 'example-days'
MARK = re.compile(r'\[\[(?:[a-z]+:)?([\w-]+)[^\]]*\]\]')
FAULTS = (('raw layout code', re.compile(r'\{[a-z][a-z-]*(?:[ :=][^}\n]*)?\}')),
          ('question mark left as a code', re.compile(r'\[\[[^\]]*\]\]')),
          ('shape outside its picture', re.compile(r'</svg>\s*<(?:rect|circle|line|path|text|polygon|ellipse|g)\b')))


def plain(s):
    return re.sub(r'[^a-z0-9]+', ' ', html.unescape(re.sub(r'<[^>]+>|\{[a-z][^}]*\}', ' ', s)).lower()).strip()


def lost(d, page):
    """How many questions the day names whose words are not on its page (the first eight words are looked for)."""
    with open(d / 'items.csv', encoding='utf-8', newline='') as f:
        stems = {r['item_id']: plain(r['stem']) for r in csv.DictReader(f)}
    text, ids = plain(page), set(MARK.findall((d / 'day.md').read_text(encoding='utf-8')))
    return sum(1 for i in ids if stems.get(i) and ' '.join(stems[i].split()[:8]) not in text), len(ids & set(stems))


def pages():
    import front_office                          # noqa: F401  sets the shared list of internal words
    import front_office_docs as fod
    dirs = sorted(p for p in HOME.iterdir() if (p / 'day.md').exists())
    return [(d, fod.day_doc(d / 'day.md')['h'].strip() + '\n') for d in dirs]


def main(a):
    if len(a) != 1 or a[0] not in ('check', 'faults', 'accept'):
        print(__doc__)
        return 2
    got, bad = pages(), 0
    if len(got) != 12:
        print('FAIL example days: %d found, 12 expected' % len(got))
        return 1
    for d, out in got:
        page = d / 'page.html'
        if a[0] == 'accept':
            page.write_text(out, encoding='utf-8', newline='\n')
        elif a[0] == 'check':
            if not page.exists() or page.read_text(encoding='utf-8') != out:
                bad += 1
                print('FAIL example day %s: the published page changed' % d.name)
        else:
            gone, named = lost(d, out)
            hits = [('of %d questions missing' % named, gone)] + [(n, len(rx.findall(out))) for n, rx in FAULTS]
            bad += sum(k for _, k in hits)
            print('%s: %s' % (d.name, '; '.join('%d %s' % (k, n) for n, k in hits if k) or 'no known fault'))
    print('example days: 12 pages, %s' % ('saved' if a[0] == 'accept' else '%d %s' % (
        bad, 'changed' if a[0] == 'check' else 'faults')))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
