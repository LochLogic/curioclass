"""Tests for the key-read gate and the picture draw before a read. Changes nothing in the repo.

    python -X utf8 scripts/test_keygate.py
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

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


def test_draw():
    class DrawLane(Fake):
        def __init__(self, root, unit, directions_tag, exits, clear):
            super().__init__(root)
            self.pause_until = 0
            self.step = dict(course='x', num='010', kind='KEY', detail='u' + unit, file='key.txt', gate=None)
            self.events, self.exits, self.clear = [], iter(exits), clear
            job = root / 'x' / 'key.txt'
            job.parent.mkdir()
            job.write_text('reader job', encoding='utf-8')
            path = root / '_scratch' / 'keyread' / ('directions-x-%s.md' % directions_tag)
            path.parent.mkdir(parents=True)
            path.write_text('student directions', encoding='utf-8')

        def queue(self, course):
            return [self.step], ''

        def py(self, *args):
            self.events.append(args)
            code = next(self.exits)
            return code, 'made 0, already there 0, failed %d' % code

        def wait_for_lead(self, key, why):
            self.events.append(('wait', key, why))
            if self.clear:
                self.mark(key)
            return self.clear

        def codex(self, step, text, model):
            self.events.append(('reader',))
            return dict(limit=False, last='finished')

        def commit(self, *args, **kw):
            return ''

        def usage_row(self, *args):
            pass

        def wait_for_pass(self, course, units):
            self.events.append(('pass', course, units))
            return True

    def run(unit, directions_tag, exits, clear):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            lane = DrawLane(root, unit, directions_tag, exits, clear)
            with patch.multiple(cl, ROOT=root, LANES={'math': ['x']}, claimed=lambda *a: [],
                                unpassed=lambda *a: ['no read'], keep_awake=lambda *a: None, porcelain=lambda: [], core_units_held=lambda c: (1, 1),
                                codex_left=lambda: (None, None)):   # never the real pool: an empty one waits for ever (L264)
                lane.run()
            return lane.events

    draw = ('scripts/keyread.py', 'draw', 'x')
    events = run('3', 'u03', [0], False)
    ok('a KEY job draws its unit with the exact directions file before the reader',
       events == [draw + ('3', '--directions', '_scratch/keyread/directions-x-u03.md'), ('reader',), ('pass', 'x', ['3'])],
       events)
    events = run('C', 'uC', [1], False)
    ok('a failed draw waits for the lead and never starts the reader',
       len(events) == 2 and events[0] == draw + ('C', '--directions', '_scratch/keyread/directions-x-uC.md')
       and events[1][:2] == ('wait', 'x:010:draw') and 'failed 1' in events[1][2], events)
    events = run('C', 'u03', [1, 1, 0], True)
    ok('the lane waits on each failure and retries draw after the lead clears it',
       [event[:2] for event in events[1::2]] == [('wait', 'x:010:draw'), ('wait', 'x:010:draw-2'), ('reader',)]
       and events[::2] == [draw + ('C',)] * 3 + [('pass', 'x', ['C'])], events)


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
        late = [u for u in units if at[('KEY', 'u' + u)] < max(i for i, r in enumerate(rows)
                                                             if r[1] == 'DAY' and r[3].split('.')[0] == u)]
        ok('%s: each unit\'s key job comes after its days (Lemay 2026-12-11)' % course, units and not late, late)
        prep = [u for u in units if rows[at[('KEY', 'u' + u)] - 1][3].split(':')[0] != 'KEYPREP %s u%s' % (course, u)]
        ok('%s: each unit\'s key job follows its KEYPREP line' % course, not prep, prep)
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
    conv = lambda s, c: lesson.markdown.markdown(s, extensions=['tables', lesson.WriteLines(c)])
    out = conv('Why?\n________\n\n____________\n\n---\n\n___\n\n<hr>\n\nEnd', 'science-grade-6')
    ok('typed underscore lines are answer lines, dividers are not', out.count('class="write"') == 2 and out.count('<hr') == 5, out)
    many = lambda n, c: lesson.lines_style('<hr class="write">' * n, c)
    ok('a long answer sheet closes up, never in K to 2', 'in; }' not in many(9, 'science-grade-5') and not many(0, 'science-grade-5') and '.32in' in many(10, 'science-grade-5')
       and '.28in' in many(16, 'science-grade-5') and '.student h3 { margin' in many(16, 'science-grade-5')
       and '.student h3 { margin' not in many(15, 'science-grade-5') and 'in; }' not in many(20, 'math-grade-2'))
    li = lesson.markdown.markdown(lesson.typed_lines('- Who: %s\n- Where: %s\n- Page __' % ('_' * 20, '_' * 40)))
    got = lesson.fill_lines(li)
    ok('labelled blanks one under another get room, at the same length', got.count('class="fill"') == 3
       and got.count('&#95;') == li.count('&#95;') and lesson.fill_lines('<p>Name %s</p>' % ('&#95;' * 20)).count('fill') == 0, got)
    ok('younger grades get more room', 'write early' in conv(rule, 'math-grade-2') and 'write middle' in conv(rule, 'math-grade-4'))


def test_waterfall():
    ok('a band token lists its grades', coursegen.band_grades('k-2') == ['k', '1', '2'] and coursegen.band_grades('3') == ['3'])
    ok('a band course gets every grade note', 'grades K TO 2'.lower() in coursegen.grade_note('k-2').lower()
       and coursegen.grade_note('k-2').count('Rules 7 to 10') >= 2)
    ok('health and PE run as two lanes on one ledger subject', cl.GEN_SUBJ['physical-education'] == 'health-pe'
       and all(c.startswith('physical-education-') for c in cl.LANES['physical-education']))
    real = cl.units_green, cl.time.sleep, cl.cleared
    try:
        with tempfile.TemporaryDirectory() as d:
            lane, state = Fake(d), {'g': {}, 'clear': set()}
            lane.subj, lane.sync = 'cs-test', (lambda: None)
            cl.LANES['cs-test'] = ['c0', 'c1']
            cl.units_green = lambda c: ('open', state['g'].get(c, 0), 4)
            cl.cleared = lambda: state['clear']

            def nap(_):
                lane.polls += 1
                if lane.polls == 1:
                    text = (Path(d) / 'WAITING').read_text(encoding='utf-8')
                    ok('the gate waits for the pilot and both courses\' units', 'pilot' in text
                       and 'c1 unit plans 0 of 4' in text, text)
                    state['g'] = {'c0': 4, 'c1': 4}
                elif lane.polls == 2:
                    state['clear'] = {cl.PILOT_KEY}
            cl.time.sleep = nap
            ok('green units and a cleared pilot open the gate', lane.wait_for_waterfall('c0') is True and lane.polls == 2,
               lane.polls)
            state['g'] = {'c1': 3}
            lane.polls, lane.stop_after = 0, 1
            cl.time.sleep = lambda _: setattr(lane, 'polls', lane.polls + 1)
            ok('the top course waits only for its own units, and STOP ends the wait',
               lane.wait_for_waterfall('c1') is False)
    finally:
        cl.units_green, cl.time.sleep, cl.cleared = real
        cl.LANES.pop('cs-test', None)


def main():
    test_waterfall()
    test_unpassed()
    test_wait()
    test_steps()
    test_draw()
    for subj, course in (('math', 'math-grade-2'), ('science', 'science-grade-4')):
        queue_order(subj, course)
    test_small()
    print('%d failed' % len(fails))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
