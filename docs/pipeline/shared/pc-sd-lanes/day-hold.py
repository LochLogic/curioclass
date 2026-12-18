"""Lemay, 2026-12-12: softly hold the day layer in the non-core sd lanes; the core four keep writing days.

    day-hold.py next <lane>   print the lane's course, next pending job and whether it is a day-layer step
    day-hold.py watch         every 15 s, for each non-core lane: if the next pending job (after the one running)
                              is a day-layer step, place STOP so the lane ends after its current job. Logs to
                              day-hold.log beside this file. Remove a lane's STOP by hand (or start-lanes.ps1) to
                              let it go on; the watcher puts it back while the hold stands. Stop the watcher to lift it.
Read-only on everything but the STOP files.
"""
import pathlib, re, sys, time, datetime

NONCORE = ['library', 'computer-science', 'cte', 'eld', 'health', 'physical-education', 'sel']
DAYKINDS = {'GATE', 'DAY', 'CHECKS', 'KEY', 'SAMPLE-READ', 'CLEANUP'}
LOG = pathlib.Path(__file__).with_name('day-hold.log')


def lanedir(l):
    return pathlib.Path(f'S:/CurioClass/_work/lanes/sd-{l}/build/lanes/{l}')


def nxt(l):
    d = lanedir(l)
    log = (d / 'run.log').read_text(encoding='utf-8', errors='replace').splitlines()
    starts = [x.split() for x in log if len(x.split()) > 5 and x.split()[2] == 'start']
    if not starts:
        return None
    course, cur = starts[-1][3], starts[-1][4]
    done = set((d / 'done.txt').read_text(encoding='utf-8').split()) if (d / 'done.txt').exists() else set()
    q = d / course / 'queue.txt'
    if not q.exists():
        return None
    for line in q.read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or '|' not in line:
            continue
        f = [x.strip() for x in line.split('|')]
        num, kind, detail = f[0], f[1], f[3]
        if not re.match(r'^\d', num) or kind == 'kind':
            continue
        if kind == 'GATE' or f'{course}:{num}' in done or num == cur:
            continue
        day = kind in DAYKINDS or (kind == 'LEAD' and detail.startswith('KEYPREP'))
        return course, cur, num, kind, detail[:40], day
    return course, cur, None, None, None, False


def say(m):
    line = '%s %s' % (datetime.datetime.now().strftime('%H:%M:%S'), m)
    print(line, flush=True)
    with LOG.open('a', encoding='utf-8') as f:
        f.write(line + '\n')


if __name__ == '__main__':
    if sys.argv[1] == 'next':
        r = nxt(sys.argv[2])
        print(r)
        sys.exit(0 if r and not r[5] else 3)
    held = set()
    say('day hold starts for ' + ', '.join(NONCORE))
    while True:
        for l in NONCORE:
            try:
                r = nxt(l)
            except Exception as e:
                say(f'{l}: could not read state ({e})')
                continue
            stop = lanedir(l) / 'STOP'
            if r and r[5]:
                if not stop.exists():
                    stop.write_text('day hold (Lemay 2026-12-12): next is %s %s %s\n' % r[2:5], encoding='utf-8')
                    say(f'{l}: STOP placed; running {r[0]} {r[1]}, next {r[2]} {r[3]} {r[4]}')
                held.add(l)
        time.sleep(15)
