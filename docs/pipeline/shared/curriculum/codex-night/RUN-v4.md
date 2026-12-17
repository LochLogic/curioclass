# Codex night reads, runner v4 (progression reads)

v4 adds a robust read of every progression, run ahead of everything but requeue.txt, because a progression fault
ripples into every scope, unit plan and day built on it. Key reads and the other plan reads run exactly as in v3.

## Before starting

1. Stop the running instances (create `_scratch\codex-night\STOP`, wait for them to end, then delete `STOP`).
2. Pull main in `S:\CurioClass` once, now (needs the stamp.py grade-band change). Check with
   `python -X utf8 scripts/stamp.py line "prog world-languages L1,L2"` (it prints JSON with two nodes).
3. Copy from this folder into `S:\CurioClass\_scratch\codex-night\`: `night_reads.py` (over the old one) and
   `progression-reads.txt`. Leave every other file, `done\` and `claims\` as they are.
4. Do not pull or change the checkout while instances run.

## Start

From `S:\CurioClass`, either one pool (progression lines go first):

    python -X utf8 _scratch\codex-night\night_reads.py --workers 6

or two pools side by side (claims are an atomic folder per line, so no line is taken twice either way):

    python -X utf8 _scratch\codex-night\night_reads.py --workers 6 --only progression
    python -X utf8 _scratch\codex-night\night_reads.py --workers 10 --only other

## Order

requeue.txt (r), progression-reads.txt (v1 to v88), golive-reads.txt (g), queue.txt (key reads), plan-reads.txt (p).
The old `prog` lines in golive-reads.txt and plan-reads.txt are skipped; every other line keeps its number.

## Progression line kinds (88 lines)

    progx <subject>               cross-grade read of the whole subject (12 lines). Advisory: footer is
                                  context-hashes, stamp.py accept refuses it. Its FIRM findings go to fix work.
    prog <subject> <grade>        one grade of a core subject (52 lines: science, math, ELA, social studies K to 12)
    prog <subject> K,1,2          a band of grades for the other eight subjects (24 lines); a PASS stamps each grade,
                                  and the subject's one dashboard cell turns green once every grade holds a stamp

Each brief reads the lens, the standards list under data/standards/, the edges and excluded notes, runs
`progression.py check`, and reads every course built on the rows (frame, scope, DEFAULTS, unit plan placement, safety
reviews). FIRM is a hard fault only (unowned or misowned standard, a broken prerequisite, re-teaching as new, wrong
content, unsafe, a sensitive-ground break, out of reach, or a progression row and a course page that contradict).
Each finding names its ripple (the course files a fix would also change) and the report lists "For the owner" the
fixes that change what a grade teaches.

## After a line

PASS on a `prog` line: `python -X utf8 scripts/stamp.py accept _scratch\codex-night\reports\<report>.md --reader
"Codex progression read"`, commit on a lead/ branch, merge by PR. FAIL and every `progx` report: the lead collects
findings by severity and proposes fixes to the owner. No progression is changed before the owner's OK, then the line
is read again.
