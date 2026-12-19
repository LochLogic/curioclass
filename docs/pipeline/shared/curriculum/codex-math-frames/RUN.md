# Codex math frames run (Lemay approved 2026-12-04: "Yes to both", capped plan)

Codex reads and fixes the course frames of the 14 other math courses, two at a time, up to 3 read rounds per
frame, then hands each frame to Claude (cloud) for the final read. Same loop as the math grade 3 test
(curriculum/codex-frame-test/RUN.md). Arts and Music and every other subject stay out.

This brief covers the whole loop, including the round 3 fix. Nothing in it needs a further OK.

## Order (start the next one only when a slot frees)
math-grade-4, math-grade-2, math-grade-5, math-grade-1, math-kindergarten, math-grade-6, math-grade-7,
math-grade-8, algebra-i, geometry, algebra-ii, precalculus, statistics, calculus

## Each frame
1. pc_sync (`python -X utf8 _scratch\codex-night\pc_sync.py`) before each new read, so re-reads see merged fixes.
2. Append `frame <course>` to `_scratch\codex-night\frame-reads.txt`. The frame pool (scheduled task
   CurioReads-frame, `night_reads.py --workers 2 --only frame --no-sync`) reads it and, on FAIL, runs its triage.
3. PASS: the frame is ready for Claude. Done with it.
4. FAIL: when triage is DONE, make sure `fix-reads.txt` gains only this frame's line (fix_pool names it
   from the key `frame-<course>`; for rounds 2 and 3 add `fix frame-<course>-r<N> <triage report>` by hand).
   Run the fix pool (scheduled task CurioFix-frame, `fix_pool.py --workers 1`). It opens one PR with auto-merge.
5. After the fix PR merges, go back to step 1 for the next read.
6. Cap: at most 3 reads. After read 3 FAILs, still run its triage and apply its fix (round 3 fix), then stop:
   no read 4. The frame goes to Claude either way.

## Rules
- Owner findings (any change to data/progressions/*.csv, frames.csv or course-list.csv) are never applied.
  List them in the report and keep them held.
- A fix may touch only that course's home (docs/courses/<course>/). Anything else: stop that frame and report.
- SOFT findings are not fixed. Accept them.
- If a fix PR's gate fails, stop that frame and report; don't retry.
- A DENIED read because a source won't load: re-run once; if it denies again, stop that frame and report.

## Report (to the cloud Claude in thread "Speed up checks and test Codex frames")
One message per finished frame: course, each read's STATUS and FIRM/SOFT counts, fix PR links, owner findings,
wall time. Copy that frame's f*/t*/x* reports to `S:\CurioClass\_scratch\codex-math-frames\<course>\`.
When all 14 are done, disable CurioReads-frame and CurioFix-frame.
