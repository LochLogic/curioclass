"""Print checks on GitHub: print the pages a change touches with headless Chrome and check them.

    python -X utf8 scripts/print_check.py [--base <sha>] [--out <file>] [<file> ...]
    python -X utf8 scripts/print_check.py --compare <base.txt> <head.txt>

The gate never prints (a full print of every page would take hours on a GitHub runner), and lesson.py's print checks
used to look for Chrome only at the PC's Windows path, so on GitHub they skipped without a word (Astra review,
2026-12-13). This script runs them for the files a pull request changes, with Chrome named by CURIO_CHROME:

- a day: its student page prints to two sides at most, and its exit ticket fits its slip (lesson.py);
- a check, facts or blank piece: its student page prints to two sides at most;
- a record sheet: it builds, and laid out at the page's width every table fits and every cell is .3 in or more.

What it prints: the day and piece files named (or `git diff --name-only <base>`); every record sheet of a course
whose items.csv changed; and when scripts/lesson.py itself changed, every record sheet plus a sample of days and
checks. Each failure is one line, `FAIL <path>: <what>`. `--compare` prints the failures in head that base lacks
and exits 1 when there are any: CI runs this script in the base commit's worktree too, so a page that already
failed does not fail the pull request. Exits 2 when Chrome is missing, so a skip is never silent.
"""
import contextlib, os, re, subprocess, sys, tempfile, zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson  # noqa: E402

ROOT = lesson.ROOT
SAMPLE_DAYS, SAMPLE_CHECKS = 40, 15   # about one in N days and checks when lesson.py changed


def sampled(p, n):
    """True for about one page in n, chosen by its path. Base and head then print the same pages. Every Nth of the list
    did not: a change that added a day moved every later pick, and an old fault on a page only head printed counted
    as new (PR 1889, science 7 day 4, 2026-12-22)."""
    return zlib.crc32(p.relative_to(ROOT).as_posix().encode()) % n == 0


def pick(files):
    files = [f.replace('\\', '/') for f in files]
    days, pieces = set(), set()
    for f in files:
        p = ROOT / f
        if not p.exists() or not re.match(r'courses/[^/]+/u[^/]+/[^/]+\.md$', f):
            continue
        (days if re.match(r'd\d{3}$', p.stem) else pieces).add(p)
    for f in files:
        m = re.match(r'data/plans/([^/]+)/items\.csv$', f)
        if m:
            pieces.update(p for p in (lesson.COURSES / m[1]).glob('u*/record*.md'))
    if 'scripts/lesson.py' in files or 'scripts/print_check.py' in files:
        pieces.update(lesson.COURSES.glob('*/u*/record*.md'))
        days.update(p for p in lesson.day_files() if sampled(p, SAMPLE_DAYS))
        pieces.update(p for p in lesson.piece_files() if p.stem.startswith('check') and sampled(p, SAMPLE_CHECKS))
    return sorted(days), sorted(pieces)


PAGE_PX = 979     # a landscape letter page less .4 in margins, 10.2 in at 96 px an inch
CELL_MIN = 29     # .3 in: room for S, H or N written by hand
MEASURE = ("<script>window.addEventListener('load', () => { const o = []; document.querySelectorAll('table')"
           ".forEach(t => { if (!t.getBoundingClientRect().width) return; const last = t.rows[t.rows.length - 1]; const ws = last ? [...last.cells].map(c => "
           "c.getBoundingClientRect().width) : []; o.push(Math.round(t.getBoundingClientRect().right) + ':' + "
           "Math.round(ws.length ? Math.min(...ws) : 999)); }); document.body.setAttribute('data-measure', "
           "o.join(',')); });</script>")


def measure(html_path):
    """Lay the sheet out at the printed page's width in headless Chrome: for each table shown, its right edge and
    its narrowest cell, in px (a sheet may hide the generated tables behind its own, as grade 2 math's do). A wide table does not show as overflow in a PDF (Chrome clips it at the page edge)."""
    t = Path(tempfile.gettempdir()) / ('measure-' + html_path.name)
    t.write_text(html_path.read_text(encoding='utf-8').replace('</body>', MEASURE + '</body>'), encoding='utf-8')
    make = getattr(lesson, 'chrome_profile', None)   # a base commit's lesson.py can predate it
    with make() if make else contextlib.nullcontext('--no-first-run') as profile:
        r = subprocess.run([str(lesson.CHROME), '--headless=new', '--no-sandbox', '--disable-gpu', '--log-level=3', '--no-first-run', profile,
                            '--window-size=%d,800' % PAGE_PX, '--virtual-time-budget=3000', '--dump-dom', t.as_uri()],
                           capture_output=True, text=True, encoding='utf-8', errors='replace')
    m = re.search(r'data-measure="([^"]*)"', r.stdout)
    return None if m is None else [tuple(map(int, x.split(':'))) for x in m[1].split(',') if x]


def check_day(p):
    d, lab = lesson.parse(p), p.relative_to(ROOT).as_posix()
    if d is None:
        return []
    c = d['head'].get('course', p.parent.parent.name)
    items, days, _, _, _ = lesson.load(c)
    out = []
    if d['sides']:
        tmp = Path(tempfile.gettempdir()) / ('curio-%s-%s.html' % (c, p.stem))
        lesson.put(tmp, lesson.page('check', lesson.student_html(d, c, items), 'student'))
        note = lesson.print_sides(tmp)
        if 'not checked' in note:
            out.append('%s: the student page did not print (%s)' % (lab, note))
        elif 'FAIL' in note:
            out.append('%s: the student page prints to more than two sides' % lab)
    drow = next((x for x in days if x['day'] == d['head'].get('day')), None)
    fit = lesson.slip_fits(d, c, items) if drow and drow['kind'] != 'Check' else None
    if fit and not fit[0]:
        out.append('%s: the exit ticket runs past its slip (%s)' % (lab, fit[1].split(' FAIL')[0]))
    return out


def check_piece(p):
    pc, lab = lesson.parse_piece(p), p.relative_to(ROOT).as_posix()
    if pc is None:
        return []
    kind = pc['head'].get('piece')
    c = pc['head'].get('course', p.parent.parent.name)
    items, _, _, errors, wrongs = lesson.load(c)
    if kind == 'record':
        try:
            out = lesson.build_piece(pc, items, wrongs, errors)
        except Exception as e:   # noqa: BLE001  a sheet that cannot build is a failure, not a crash
            return ['%s: the record sheet does not build (%s)' % (lab, type(e).__name__)]
        ms = measure(out / (p.stem + '.html'))
        if ms is None:
            return ['%s: the record sheet did not lay out in Chrome' % lab]
        fails = []
        wide = [k + 1 for k, (right, _) in enumerate(ms) if right > PAGE_PX + 1]
        thin = [k + 1 for k, (_, cell) in enumerate(ms) if cell < CELL_MIN]
        if wide:
            fails.append('%s: the record sheet is wider than the page (table %s)' % (lab, ', '.join(map(str, wide))))
        if thin:
            fails.append('%s: the record sheet has cells under .3 in wide (table %s)' % (lab, ', '.join(map(str, thin))))
        return fails
    if kind in ('check', 'facts', 'blank') and not (kind == 'blank' and p.stem.startswith('key')):
        if lesson.check_piece(pc, items):
            return []   # the gate reports a piece that fails its own checks; it is not built
        out = lesson.build_piece(pc, items, wrongs, errors)
        note = lesson.print_sides(out / (p.stem + '-student.html'))
        if 'not checked' in note:
            return ['%s: the student page did not print (%s)' % (lab, note)]
        if 'FAIL' in note:
            return ['%s: the student page prints to more than two sides' % lab]
    return []


def main(a):
    if a[:1] == ['--compare']:
        base = set(Path(a[1]).read_text(encoding='utf-8').splitlines()) if Path(a[1]).exists() else set()
        new = [x for x in Path(a[2]).read_text(encoding='utf-8').splitlines() if x.startswith('FAIL') and x not in base]
        print('print checks: %d new failure(s) against the base' % len(new))
        for x in new:
            print(x)
        return 1 if new else 0
    out, base, files = None, None, []
    it = iter(a)
    for x in it:
        if x == '--out':
            out = Path(next(it))
        elif x == '--base':
            base = next(it)
        else:
            files.append(x)
    chrome = os.environ.get('CURIO_CHROME')
    if chrome:
        lesson.CHROME = Path(chrome)   # also for a base commit whose lesson.py predates CURIO_CHROME
    if not lesson.CHROME.exists():
        print('print checks: no Chrome at %s (set CURIO_CHROME)' % lesson.CHROME)
        return 2
    if base:
        files += subprocess.run(['git', 'diff', '--name-only', base, 'HEAD'], capture_output=True, text=True,
                                cwd=ROOT, check=True).stdout.split()
    days, pieces = pick(files)
    fails = []
    for p, fn in [(p, check_day) for p in days] + [(p, check_piece) for p in pieces]:
        try:
            fails += fn(p)
        except Exception as e:   # noqa: BLE001  one page that cannot be checked never stops the rest
            fails.append('%s: not checked (%s: %s)' % (p.relative_to(ROOT).as_posix(), type(e).__name__, str(e)[:80]))
    text = ''.join('FAIL %s\n' % x for x in sorted(fails))
    print('print checks: %d day(s), %d piece(s) printed, %d failure(s)' % (len(days), len(pieces), len(fails)))
    print(text, end='')
    if out:
        out.write_text(text, encoding='utf-8')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
