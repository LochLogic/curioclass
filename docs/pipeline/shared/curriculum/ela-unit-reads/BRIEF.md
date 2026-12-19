# Trusted final read: unit plans {units} of {course} (ELA)

You are Claude doing the trusted final read of unit plans of the Curio Class curriculum, in the repository at
/home/user/curioclass. Read cold. Do not open anything under docs/reviews/, earlier read reports, the project's shared
files, or git history. Never run git. Other readers work on other units at the same time: touch only your own unit
plan files (docs/courses/{course}/sNN.md for the units listed).

Read each unit as its own read with its own report. Read the shared context once, then the units one at a time.

## The layer read (one home per unit)
- docs/courses/{course}/sNN.md, in full, for each unit NN in: {units}.

## The layers above (judge the unit plan against these; they are green and are NOT edited)
- docs/courses/{course}/frame.md: the unit's row and every line naming the unit (seams, checks, safety, cross-subject).
- docs/courses/{course}/scope-and-sequence.md: the unit's section, course-level checks, and lines naming it.
- data/plans/{course}/days.csv: the unit's rows (scope columns: day, stretch, unit, kind, goal, skills, codes, assess,
  school_day, note, shows, check_min, retrieves; ELA has no tools, supplies or safety columns: content notes live in
  note). Print them with a short Python csv script.
- The progression rows the unit places: data/progressions/ela.csv (rows named in the unit's skills; check
  ela-excluded.csv for anything excluded at this grade), one hop along `assumes`/`hands_on` where the plan claims a
  handoff.
- Context, once: docs/RUBRIC-ELA.md (skim the parts that bind unit plans), docs/agents/lenses/ela.md,
  docs/courses/{course}/DEFAULTS.md if present, AGENTS.md "Reads and stamps" bullets "What a read fails on" and
  "Layers align up". Standards: grep only the codes named, in data/standards/ccss-ela-standards-full.txt (grades 6-12
  may also need ccss-literacy-6-12.txt). Named texts: data/plans/ela-texts.csv where the plan cites one.

## Layers align up
Section plans (docs/courses/{course}/uNN-*.md), days and items are BELOW the unit plan: do not open them except to
confirm a finding, and never fail the unit plan for disagreeing with them (list such disagreements under "For the
layers below"). If the frame, scope, days.csv or a progression row itself makes the unit plan impossible or wrong,
list it under "For the layer above" with the exact suggested change; never edit those files.

## Check each unit plan
1. Agreement with the layers above: day span, sections and their days, kinds, goals, skills and codes per day,
   assessed days, readiness/retrieval days, seams and handoffs, course-level checks, and safety and sensitivity
   and content controls (mature or graphic content in texts, slurs,
   trauma topics, personal or family writing, online work, text licensing and excerpt limits) match the frame, scope and days.csv. Mechanical fields filled from data
   must match the data.
2. The text and writing arc: the unit's texts exist as named (author, title, date, edition or source), are
   available as the plan says (public domain, licensed, excerpt within fair use), and fit the grade's complexity;
   reading, writing, speaking and foundational skills build across the unit toward the end task; model texts and
   mentor sentences are correct.
3. Each exit and check item: one ask; measures the goal with a new case (no stem, picture or caption gives it away;
   not passable by elimination; kind matches the goal's verb); assessed only after it is taught.
4. Facts, dates, names, places, attributions, quotations, quotations, titles, authors, publication
   dates, and what happens in a text are right; every fact
   has a named source or "source to check". Use web search sparingly, only for a fact you genuinely doubt.
5. Time fits about 30 children in the day's minutes; as a teacher with no prep time the unit can be taught well.
6. Run `python -X utf8 scripts/unitplan.py check {course}` and report lines naming your units' sNN.md files (lines
   naming uNN-*.md section files are the layer below: list them for the layers below, do not fix them).

## Severity (AGENTS.md)
FIRM is a hard fault only: unsafe; wrong content or fact; a part that cannot run in its minutes (show the arithmetic);
a claim the source does not support; the unit plan contradicting itself or the layers above; a ladder gap. Everything
else (a weaker exit, an exit passable by pointing in K-2, wording, taste) is SOFT and never fails the read. List at
most about 8 SOFTs per unit.

## Fix
After each read, fix every FIRM in that unit's sNN.md ONLY, the smallest change that removes the fault. Fix a SOFT only
when it is a one-line change in a line you are already editing. US spelling, no em dashes, "Curio Class" in full, no
product or company names. Ids are never renamed. Keep any generated tables as they are unless they are wrong against
data (then `python -X utf8 scripts/plan.py tables {course}` may regenerate them; do not let it touch other units: if
it would, fix by hand instead). Re-run unitplan.py check: 0 failures on your sNN.md files. If a FIRM cannot be fixed in
the unit plan (it needs a frame, scope, days.csv or row change), that unit's read stays FAIL.

## Output
For each unit, write /tmp/unit-reads/{course}-sNN.md in exactly this shape (no read-hashes footer; the lead adds it).
STATUS must be line 1.

STATUS: PASS   (or STATUS: FAIL if any FIRM remains unfixed)
Line: unit {course} NN (trusted final read)

One paragraph: what was read and the verdict as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |

Counts: N FIRM, M SOFT.

For the layer above: (exact suggested changes, or "none")
For the layers below: (short list, or "none")

Checked: (bullets, briefly)

Not checked: section plans, days, items.

The read found N FIRM. Fixed in the unit plan and re-checked: (numbered, what changed where; or "none")
unitplan.py check: 0 failures on sNN.md. Result after fixes: PASS.

Final message to the lead: per unit one line (STATUS, FIRM found/fixed, SOFT, any "For the layer above"), under 150
words in all.
