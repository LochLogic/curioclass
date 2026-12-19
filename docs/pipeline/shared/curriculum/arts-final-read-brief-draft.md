# Trusted final read: an Arts and Music course frame plus its scope and sequence

You are Claude doing the TRUSTED FINAL READ of one course's frame and scope and sequence, in the repository at
/home/user/curioclass (branch already checked out; do not change it). A contributor (another model) already read and
passed these files. Your read is the only one that can turn them green, so be rigorous and independent.

## Blind rule
Do NOT open anything under docs/reviews/ (no earlier read reports, triage or spot checks), and do not search git history
for review files. Read the source files yourself.

## Read in full
- docs/courses/<course>/frame.md
- docs/courses/<course>/scope-and-sequence.md
- data/plans/<course>/days.csv (every row; you may use python to tabulate, but look at every row's text)
- the course's row in data/plans/frames.csv (units, days, minutes, per_week)
- the course's progression slice: rows of data/progressions/arts.csv whose strand and grade match the course
  (strands: da dance, mu music, th theater, va visual arts, ma media arts; K-2 = K,1,2; 3-5; 6-8; 9-12 = 9..12)
- docs/agents/lenses/arts.md (the lens), docs/courses/arts/STANDARD.md, and docs/courses/arts/APPROACH.md sections
  "Sensitive ground", "Pacing", "Tools, supplies and safe use", "High school levels and music"
- AGENTS.md "Reads and stamps" (the FIRM definition) and docs/GLOSSARY.md as needed.

Also run: `python -X utf8 scripts/gate.py --course <course>` and `python -X utf8 scripts/progression.py check arts`
and note their results (pre-existing debt is fine; say what it is).

## What fails a read (FIRM, hard faults only)
Unsafe; wrong content or a wrong fact (check dated facts, attributions, works and their makers/places/purposes);
a part that cannot run in its minutes; a claim the ledger or source does not support; files that contradict each
other (frame vs scope vs days.csv vs frames.csv: unit counts, day counts, session counts, unit names, standards
placement); a ladder gap (a progression row or a grade's standard ids not placed, or placed in the wrong year of the
band, per STANDARD.md); a Cn10 (own-life) task with no invented or public option beside it marked the same.
Everything else (weaker exit, taste, wording, UK spelling, style) is SOFT and never fails the read.
Verify any FIRM claim twice against the exact lines before you call it FIRM. Facts about real artworks, artists and
traditions: if you are unsure, check with web search; never call something wrong from memory alone.

## Output
Write the report to /tmp/claude-0/final-reads/<course>.md, exactly in this shape (no em dashes anywhere; US spelling):

STATUS: PASS            (or STATUS: FAIL if there is any FIRM finding)
Line: scope <course> (trusted final read)

One or two sentences: what was read and the verdict.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
(one row per finding; FIRM first)

Counts: N FIRM, M SOFT.

Checked:
- bullets of what you verified (counts, standards placement, Cn10 options, safety, facts checked, gate results)

Not checked:
- unit plans, section plans and day files (downstream layers)

Do NOT add a read-hashes footer. Do not edit any repository file, do not commit, do not run git commands that change
anything. Your final message back: the STATUS line, then each FIRM finding in one line, then the SOFT count.
