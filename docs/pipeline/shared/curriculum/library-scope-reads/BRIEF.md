# Trusted final read: scope and sequence of {course} (library and research skills)

You are Claude doing the trusted final read of ONE layer of the Curio Class curriculum, in the repository at
/home/user/curioclass. Read it cold. Do not open anything under docs/reviews/, earlier read reports, the project's
shared files, or git history of reviews: judge the text as it stands. Never run git (no commit, stash, checkout).

## The layer read
- docs/courses/{course}/scope-and-sequence.md (in full)
- data/plans/{course}/days.csv: every row, these scope columns in full: day, stretch, unit, kind, goal, skills, codes,
  assess, school_day, note, retrieves. Other columns (shows, check_min, and any others) are day-layer fields written
  later: do not read or judge them. Use a short
  Python csv script to print only the scope columns.
Both are the scope's home. They must agree with each other.

## The layers above (judge the scope against these; they are green and are NOT edited)
- docs/courses/{course}/frame.md (in full) and the course's rows in data/plans/frames.csv and data/plans/course-list.csv
- The progression rows the course owns: data/progressions/library.csv, rows selected by course-list `rows` =
  `{rows}` (grade:G = every row of that grade, grade:6|7|8 = every row of grades 6, 7 and 8; prefix:P = every row whose skill_id starts with P; also check
  data/progressions/library-excluded.csv for anything excluded at this grade)
  (read those rows in full; open other rows only where an `assumes`, seam or handoff names them)
- Context, once: docs/agents/lenses/library.md, docs/courses/library/STANDARD.md and APPROACH.md, data/progressions/library-edges.md, docs/courses/{course}/DEFAULTS.md if present, AGENTS.md
  "Reads and stamps" bullets "What a read fails on" and "Layers align up". Standards: grep only the codes named, in data/standards/aasl-2018.txt (and ccss-literacy-6-12.txt or
  ccss-ela-standards.txt only if such a code is named). AASL text is never copied into our files (lens rule).

## Layers align up
Judge the scope against itself and the layers ABOVE. Unit plans (docs/courses/{course}/sNN.md), section plans, days and
items are BELOW: do not open them except to confirm a finding, and never fail the scope for disagreeing with them (list
such disagreements under "For the layers below"). If the frame or a progression row itself makes the scope impossible
(unreachable in its minutes, false fact), list it under "For the layer above" and do not edit those files.

## Check
1. Agreement with the frame: unit count, order and names; per-unit day spans and counts; course-level check and respond
   days; total days, minutes, sessions per week; the frame's per-unit anchors, checks, end-of-unit assessments,
   readiness/support/retrieval days, seams and safety controls are carried into days.csv where the frame places them.
2. Every progression row the course owns is placed (taught and assessed) and nothing another grade or course owns is
   claimed as owned. Orders the rows' `assumes` require hold. Standard codes in days.csv exist and are used correctly
   (a `~` partial code is not counted as completed).
3. days.csv is internally sound: days numbered 1..N with no gaps; stretch/unit values match the scope's units; kinds are
   valid; each assessed day measures what was taught before it; review is named as review; school_day/week claims
   are right (show arithmetic only where in doubt).
4. Facts, dates, names, places, attributions, primary sources (author, date, title), quantities, and safety or
   sensitivity controls (online work and device use, open-web searching, privacy and personal or family information,
   upsetting results, age-appropriate sources, copyright and fair use claims) in the scope and days.csv are right, and the controls match the
   frame and progression rows.
   Use web search sparingly, only for a fact you genuinely doubt.
5. Run `python -X utf8 scripts/sequence.py check {course}` and `python -X utf8 scripts/frame.py check` and report any line naming this course.

## Severity (AGENTS.md)
FIRM is a hard fault only: unsafe; wrong content or fact; a part that cannot run in its minutes; a claim the source
does not support; the scope and days.csv contradicting each other or the frame/progression; a ladder gap (assessed
before taught, an owned row never placed). Everything else (weaker wording, taste, style, precision) is SOFT and never
fails the read. Accept recurring minor style notes without listing more than a few.

## Fix
After the read, fix every FIRM in the scope's home ONLY (scope-and-sequence.md and/or days.csv), the smallest change
that removes the fault. Keep days.csv valid CSV (use Python's csv module for any days.csv edit; keep column order and
quoting style; never re-flow other rows). Fix a SOFT only when it is a one-line change in a line you are already
editing. Use US spelling, no em dashes, "Curio Class" in full, no product or company names. Ids are never renamed.
Other readers work on OTHER courses in the same checkout at the same time: touch only your course's two files.
A days.csv edit that a day's `shows` field or a unit plan quotes can trip the gate: if the gate shows a new failing
line caused by your edit, revert that edit, keep the finding FIRM in the report only if the fault remains, else
log it under "For the layers below". Then re-run sequence.py check, and `python -X utf8 scripts/gate.py --course {course}` (it must print 0 new failing
lines; a stored baseline already exists). If a FIRM cannot be fixed in the scope's home, the read stays FAIL.

## Output
Write the report to /tmp/scope-reads/{course}.md in exactly this shape (no read-hashes footer; the lead adds it):

STATUS: PASS   (or STATUS: FAIL if any FIRM remains unfixed)
Line: ss {course} (trusted final read)

One paragraph: what was read and the verdict.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |

Counts: N FIRM, M SOFT.

For the layer above: (or "none")
For the layers below: (short list, or "none")

Checked: (bullets: the arithmetic and facts you verified, briefly)

Not checked: unit plans, section plans, days, items.

The read found N FIRM. Fixed in the scope and re-checked: (numbered, what changed where; or "none")
SOFT fixes applied: ... Other SOFTs accepted. sequence.py check: ...; gate: 0 new failing lines. Result after fixes: PASS.

Final message to the lead: STATUS, counts, files changed (paths), gate result, in under 120 words.
