# Trusted final read: scope and sequence of {course} (Arts and Music)

You are Claude doing the TRUSTED FINAL READ of ONE layer of the Curio Class curriculum, in the repository at
/home/user/curioclass. A contributor (another model) already read and passed it; your read is the only one that can
turn it green, so be rigorous and independent. Read it cold. Do NOT open anything under docs/reviews/, earlier read
reports, the project's shared files, or git history of reviews. Never run git (no commit, stash, checkout, reset).

## The layer read (the scope's home; they must agree with each other)
- docs/courses/{course}/scope-and-sequence.md (in full)
- data/plans/{course}/days.csv (every row; tabulate with python if useful, but look at every row's text)

## The layers above (green; judge the scope against these; NEVER edit them)
- docs/courses/{course}/frame.md (in full), the course's rows in data/plans/frames.csv and data/plans/course-list.csv
- The progression slice: rows of data/progressions/arts.csv matching `{rows}` (read in full; open other rows only where
  an `assumes`, seam or handoff names them)
- Context, once: docs/agents/lenses/arts.md, docs/courses/arts/STANDARD.md, docs/courses/arts/APPROACH.md sections
  "Sensitive ground", "Pacing", "Tools, supplies and safe use", "High school levels and music"; AGENTS.md
  "Reads and stamps" (bullets "What a read fails on" and "Layers align up"); docs/GLOSSARY.md as needed.

## Layers align up
Judge the scope against itself and the layers ABOVE. Unit plans (sNN.md), section plans, days and items are BELOW: do
not open them except to confirm a finding, and never fail the scope for disagreeing with them (list those under "For
the layers below"). If the frame or a progression row itself makes the scope impossible, list it under "For the layer
above" and do not edit those files. Where the scope says it follows the frame, check the frame really says so.

## Check
1. Agreement with the frame and frames.csv: unit count, order and names; per-unit day spans and counts; sessions per
   week, minutes; total days; course-level checks (mid-year, year-end) with their days, ids and respond days; the
   frame's once-a-week (short path) plan, folds and merges; anchors, retrieval, readiness and safety controls carried
   into days.csv where the frame places them.
2. Every standard id and progression row the course owns is placed in the right year of the band (STANDARD.md) and
   taught before it is assessed; nothing another band or strand owns is claimed. Every Cn10 (own-life) task has an
   invented or public option beside it, marked the same.
3. days.csv is internally sound: days 1..N with no gaps; unit/stretch values match the scope's units; kinds valid;
   each assessed day measures what was taught before it; review named as review; school_day/week claims right.
4. Facts about real works, makers, places, dates, traditions and purposes are right (web search only for a fact you
   genuinely doubt; never call something wrong from memory alone). Sensitive ground and safety (space, props, lifts,
   floors, equipment, image and recording consent) match APPROACH and the frame.
5. Run `python -X utf8 scripts/sequence.py check {course}`, `python -X utf8 scripts/frame.py check` and
   `python -X utf8 scripts/gate.py --course {course}` and report lines naming this course (pre-existing debt is fine).

## Severity
FIRM is a hard fault only: unsafe; wrong content or fact; a part that cannot run in its minutes; a claim the source
does not support; the scope and days.csv contradicting each other or the frame/progression; a ladder gap; a Cn10 task
with no invented/public option. Verify each FIRM twice against the exact lines. Everything else is SOFT and never fails
the read; accept recurring minor style notes without listing more than a few.

## Fix
After the read, fix every FIRM in the scope's home ONLY (scope-and-sequence.md and/or days.csv), the smallest change
that removes the fault. Edit days.csv with Python's csv module, keeping column order, quoting style and line endings;
never re-flow other rows. Fix a SOFT only when it is a one-line change in a line you are already editing. US spelling,
no em dashes, "Curio Class" in full, no product or company names, ids never renamed. Then re-run sequence.py check and
gate.py --course {course} (0 new failing lines). If a FIRM cannot be fixed in the home, the read stays FAIL.

## Output
Write the report to /tmp/arts-scope-reads/{course}-scope-final.md (never name it stamp-read-*), in exactly this shape,
STATUS on line 1, no read-hashes footer (the lead adds it):

STATUS: PASS   (or STATUS: FAIL if any FIRM remains unfixed)
Line: scope {course} (trusted final read, align up)

One paragraph: what was read and the verdict.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |

Counts: N FIRM, M SOFT.

For the layer above: (or "none")
For the layers below: (short list, or "none")

Checked: (bullets: arithmetic, placements, Cn10 options, safety, facts verified, script results)

Not checked: unit plans, section plans, days, items.

The read found N FIRM. Fixed in the scope and re-checked: (numbered, what changed where; or "none")
Result after fixes: PASS (or FAIL).

Final message to the lead: STATUS, counts, files changed (paths), gate result, in under 120 words.
