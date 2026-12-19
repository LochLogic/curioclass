# Codex frames run: science, then ELA, then social studies (Lemay approved 2026-12-04: "Okay, go on all 3")

Same loop as the math frames run (curriculum/codex-math-frames/RUN.md), which finished 2026-12-04. Codex reads and
fixes each course frame, two at a time, at most 3 read rounds per frame (round 3 fix included), then hands the frame
to Claude (cloud) for the final read. Arts and Music and math stay out. This brief covers the whole loop; nothing in
it needs a further OK.

## Order (start the next one only when a slot frees)
Science: science-kindergarten, science-grade-1, science-grade-2, science-grade-3, science-grade-4, science-grade-5,
science-grade-6, science-grade-7, science-grade-8, biology, chemistry, physics, earth-and-space-science,
environmental-science.
ELA: english-language-arts-kindergarten, then grades 1 to 12 (english-language-arts-grade-1 ... -grade-12).
Social studies: social-studies-kindergarten, social-studies-grade-1 to -grade-5,
world-geography-and-ancient-civilizations-i, world-geography-and-ancient-civilizations-ii,
civics-government-and-civic-life, world-history-i, world-history-ii, us-history-i, us-history-ii, economics,
us-government-and-politics, psychology.

## Setup
- Re-use the math driver (_scratch\codex-math-frames\driver.py, task CurioMathFrames) with this list, or a copy of it
  in _scratch\codex-frames\ with its own task; keep its DENIED auto-retry, heartbeat, home rule and apply_patch
  report writes (PR 490). Re-enable CurioReads-frame and CurioFix-frame (or the driver's equivalents).
- Earlier Codex frame reports for these courses (Dec 1 to 2, old rubric) are archived; don't count them as reads.

## Each frame (unchanged from math)
pc_sync before each read; read; on FAIL triage, then fix_pool (one PR, auto-merge); re-read after the fix merges;
cap 3 reads, round 3 fix still applied. PASS or capped: report to Claude for the final read.

## Rules (unchanged)
- Fixes only in docs/courses/<course>/ (fix_pool frame_home). Out-of-home findings are logged "for other layers".
- Owner findings (data/progressions/*.csv, frames.csv, course-list.csv, standards files) are never applied; list them.
- SOFT findings are not fixed. A fix PR whose gate fails: stop that frame and report.
- A DENIED read: auto-retry once; if it denies again, stop that frame and report.

## Pace
Two frames at a time. Pause before starting a new frame if Codex usage passes about 70 percent of the week's window,
and tell Claude. Report to Claude in this thread, one message per finished frame (course, each read's STATUS and
FIRM counts, fix PRs, owner and other-layer items). Copy each frame's reports to _scratch\codex-frames\<course>\.
When all are done, disable the run's tasks.
