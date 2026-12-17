# Codex night reads, runner v3 (plan reads for read stamps)

**Superseded by RUN-v4.md (2026-12-01): use night_reads.py v4 and its two pools. Kept as a record.**

v3 adds a second kind of read. The key-read lines (requeue.txt, queue.txt) run exactly as in v2. New: read-stamp
lines for unit plans, course frames, scopes and sequences, progression grades and days, the cells that left green
when read stamps went on (later.csv L182, 2026-12-01).

## Before starting

1. Stop the running instances (create `_scratch\codex-night\STOP`, wait for them to end, then delete `STOP`).
2. Pull main in `S:\CurioClass` once, now, so `scripts/stamp.py` has the `line` and `accept` commands. Check with
   `python -X utf8 scripts/stamp.py line "unit science-grade-2 1"` (it prints JSON).
3. Copy from this folder into `S:\CurioClass\_scratch\codex-night\`: `night_reads.py` (over the old one),
   `golive-reads.txt` and `plan-reads.txt`. Leave `queue.txt`, `requeue.txt`, `done\` and `claims\` as they are.
4. Do not pull or change the checkout while instances run. The runner hashes every file a plan read covers before
   and after the read; a change in between spoils that run and it is retried.

## Start

From `S:\CurioClass`, same as before:

    python -X utf8 _scratch\codex-night\night_reads.py --workers 6

## Order

requeue.txt (r1, r2, ...), golive-reads.txt (g1, ...: science K to 3, 121 lines), queue.txt (key reads), then
plan-reads.txt (p1, ...: everything else, 835 lines, go-live order). Lines are read again before each pick, so files
can be appended to while instances run.

## Line kinds (plan reads)

    prog <subject> <grade>      that grade's progression rows
    scope <course>              the course frame and its scope and sequence
    unit <course> <n>           one unit plan (its section plans read for context)
    days <course> <a>-<b>       up to five days of one section

## After a line

Report first line: `STATUS: PASS` (no FIRM finding), `FAIL`, `BLOCKED` or `DENIED`. FAIL lines are listed in
`failed.txt`. For each PASS report, the lead (cloud or PC) runs:

    python -X utf8 scripts/stamp.py accept _scratch\codex-night\reports\<report>.md --reader "Codex night read"

It copies the report to docs/reviews/<course>/stamp-read-<report>.md and stamps every node, but refuses if any file
changed since the read. Commit on a lead/ branch and merge by PR. FAIL findings go to fix work, then the line is read
again.
