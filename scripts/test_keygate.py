"""Tests for the key-read gate (2026-11-30): a unit's days start only after a recorded pass. Changes nothing in the repo.

    python -X utf8 scripts/test_keygate.py
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import codex_lane as cl  # noqa: E402
import coursegen  # noqa: E402
import day_skeleton  # noqa: E402
import keyread  # noqa: E402
import lesson  # noqa: E402

fails = []


def ok(name, cond, extra=''):
    print('%s %s %s' % ('ok  ' if cond else 'FAIL', name, '' if cond else extra))
    if not cond:
        fails.append(name)


class Fake(cl.Lane):
    def __init__(self, d, stop_after=0):
        self.dir, self.subj, self.lines, self.polls, self.stop_after = Path(d), 'math', [], 0, stop_after

    def log(self, line):
        self.lines.append(line)

    def stopped(self):
        return bool(self.stop_after) and self.polls >= self.stop_after


def test_unpassed():
    real = keyread.status, keyread.unit_items
    try:
        table = {'1': ('pass', 'ok'), '2': ('changed', 'two items unread'), '3': ('none', 'no read')}

        def st(course, unit):
            if unit == '4':
                raise ValueError('half-written table')
            return table[unit]
        keyread.status, keyread.unit_items = st, lambda c, u: []
        left = cl.unpassed('x', ['1', '2', '3', '4', 'C'])
        ok('only a pass opens a unit; a changed, missing or unreadable one does not', len(left) == 3, left)
        ok('C with no items is skipped', not any(x.startswith('unit C') for x in left), left)
        table['C'] = ('fail', 'bad item')
        keyread.unit_items = lambda c, u: [{'item_id': 'C-1'}]
        ok('C with items must pass', len(cl.unpassed('x', ['C'])) == 1)
    finally:
        keyread.status, keyread.unit_items = real


def test_wait():
    real = cl.unpassed, cl.time.sleep
    try:
        with tempfile.TemporaryDirectory() as d:
            lane, state = Fake(d), {'left': ['unit 1: fail, bad item']}
            waiting, done = Path(d) / 'WAITING', Path(d) / 'done.txt'

            def nap(_):
                lane.polls += 1
                if lane.polls == 1:
                    ok('WAITING names the unit on its third line', 'unit 1' in waiting.read_text(encoding='utf-8').splitlines()[2])
                    done.write_text('x:key-read\n', encoding='utf-8')       # the lead's `done` must not end the wait
                    waiting.unlink()                                        # nor must deleting WAITING
                elif lane.polls == 2:
                    ok('WAITING comes back after it is deleted', waiting.exists())
                    state['left'] = []
            cl.unpassed, cl.time.sleep = (lambda c, u: state['left']), nap
            ok('a recorded pass ends the wait', lane.wait_for_pass('x', ['1']) is True and lane.polls == 2, lane.polls)
            ok('WAITING is cleared after the pass', not waiting.exists())
            waiting.write_text('t\nkey: x:070\nanother wait\n', encoding='utf-8')
            lane.wait_for_pass('x', ['1'])
            ok('another step\'s WAITING is left alone', waiting.exists())
            waiting.unlink()
            lane.polls, lane.stop_after, state['left'] = 0, 1, ['unit 1: fail, x']
            ok('STOP ends the wait without a pass', lane.wait_for_pass('x', ['1']) is False)
    finally:
        cl.unpassed, cl.time.sleep = real


def test_steps():
    s = [{'kind': 'DAY', 'detail': '3.1+3.2', 'num': '010'}, {'kind': 'DAY', 'detail': '3.3', 'num': '011'},
         {'kind': 'DAY', 'detail': '4.1', 'num': '020'}]
    ok('a day job names its unit', cl.day_unit(s[0]) == '3')
    ok('the first day job of a unit needs the pass', cl.first_days(s, s[0], 'x', set()))
    ok('a later day job of the unit does not', not cl.first_days(s, s[1], 'x', {'x:010'}))
    ok('the next unit needs its own pass', cl.first_days(s, s[2], 'x', {'x:010', 'x:011'}))
    ok('a KEY CHECK line names its units', cl.check_units('KEY CHECK units 1 2 C: every unit') == ['1', '2', 'C'])
    try:
        cl.check_units('KEY CHECK: none')
        ok('a KEY CHECK line with no units is an error', False)
    except ValueError:
        ok('a KEY CHECK line with no units is an error', True)
    ok('the read tables are committed with the job', 'data/plans/reads.csv' in cl.SHARED_OK)


def queue_order(subj, course):
    with tempfile.TemporaryDirectory() as d:
        a = argparse.Namespace(subject=subj, courses=[course], out=d, probe=False, texts=False, read_units=4,
                               day_min=4, day_max=6)
        code = coursegen.main_gen(a)
        ok('%s: the queue is made' % course, code == 0)
        rows = [[x.strip() for x in ln.split('|')] for ln in (Path(d) / 'queue.txt').read_text(encoding='utf-8').splitlines()
                if not ln.startswith('#')]
        at = {}
        for i, r in enumerate(rows):
            at.setdefault((r[1], r[3]), i)
        units = sorted({r[3].split('.')[0] for r in rows if r[1] == 'DAY'}, key=int)
        early = [u for u in units if at[('KEY', 'u' + u)] > min(i for i, r in enumerate(rows)
                                                              if r[1] == 'DAY' and r[3].split('.')[0] == u)]
        ok('%s: each unit\'s key job comes before its days' % course, units and not early, early)
        check = [i for i, r in enumerate(rows) if r[1] == 'LEAD' and r[3].startswith('KEY CHECK')]
        ok('%s: one KEY CHECK, after cleanup and before the retool stop' % course, len(check) == 1
           and [r[1] for r in rows].index('CLEANUP') < check[0] < [r[1] for r in rows].index('RETOOL'), check)
        named = cl.check_units(rows[check[0]][3])
        has_c = any(r[1] == 'CHECKS' for r in rows)
        ok('%s: it names every unit, and C only with check days' % course,
           [u for u in named if u != 'C'] == units and ('C' in named) == has_c
           and (('KEY', 'uC') in at) == has_c, named)
        text = next(Path(d).glob('*-key-*.txt')).read_text(encoding='utf-8')
        ok('%s: the key job is only the reader\'s brief' % course, 'briefs/key-read.md' in text and 'gate.py' not in text
           and 'Edit only' not in text and '{' not in text)


def test_small():
    for name in ('pencil', 'pencils', 'folder', 'folders', 'student page', 'reading copies'):
        ok('%s is never scored work' % name, name in day_skeleton.SUPPLIES)
    ok('a notebook still can be', 'notebook' not in day_skeleton.SUPPLIES)
    r = subprocess.run([sys.executable, '-X', 'utf8', str(ROOT / 'scripts' / 'lesson.py'), 'build', 'x/d001.md'],
                       capture_output=True, text=True, timeout=120)
    ok('lesson.py build refuses a page path before it builds', r.returncode != 0 and 'Nothing was built' in r.stderr,
       r.stdout[-200:] + r.stderr[-200:])
    for raw, n in (('Answer: ' + '_' * 60, 60), ('a ____ b ____ c', 8)):
        out = lesson.markdown.markdown(lesson.typed_lines(raw), extensions=['tables'])
        ok('answer lines keep their length: %s' % raw[:14], out.count('&#95;') + out.count('_') == n
           and '<strong>' not in out, out[:120])
    rule, svg = '_' * 10, '<svg><text>____</text></svg>'
    ok('a full-width rule and drawing text are left alone', lesson.typed_lines(rule) == rule and lesson.typed_lines(svg) == svg)


def main():
    test_unpassed()
    test_wait()
    test_steps()
    for subj, course in (('math', 'math-grade-2'), ('science', 'science-grade-4')):
        queue_order(subj, course)
    test_small()
    print('%d failed' % len(fails))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
