# Trusted final read: health-grades-k-to-2 section(s) 2.1, plans, pieces and days

You are Claude doing the trusted final read of part of the Curio Class curriculum, in the repository at /tmp/hlr:
course health-grades-k-to-2, section(s) 2.1 (section plans and pieces: layer "section") and every day of those sections
(days 6-13 (12 and 13 are course-level check and respond days kept in this folder): layer "day"). A Codex lane job just wrote these plans and days on the current kit (KIT-VERSION 20, day engines).
Your read decides whether they are right. Read cold: do not open anything under
docs/reviews/, /tmp/hlr-r/ (except this brief), earlier read reports, /mnt/project-files/, _scratch/ or git history. Never run git. Other readers work on
other sections at the same time: edit only your own sections' files (below), never a CSV.

## What you read (the layers read)
- Each section plan docs/courses/health-grades-k-to-2/u02-1.md of your sections, in full.
- Its pieces: every .md file in courses/health-grades-k-to-2/u02-1/ that is not a day file. Pieces of other sections that your
  days name in leans_on are read only where your day uses them.
- Its days: courses/health-grades-k-to-2/u02-1/dNNN.md, each in full, in order.

## The layers above (green; judge against them; never edit them)
- docs/courses/health-grades-k-to-2/s02.md (the unit plan, in full).
- data/plans/health-grades-k-to-2/days.csv rows of your days (all columns); items.csv, wrongs.csv, parts.csv, materials.csv
  and other CSV rows your sections and days use (`grep` by id or day; never print a whole CSV).
- docs/courses/health-grades-k-to-2/scope-and-sequence.md and frame.md: only lines naming the unit, its days and course-wide
  rules (minutes, observation, safety). docs/courses/health-grades-k-to-2/DEFAULTS.md.
- docs/courses/ENGINES.md (in full: engines, role words, the `Show:` list, the four invariants, "Rules across
  engines"); `python -X utf8 scripts/dayshape.py shape --course health-grades-k-to-2`; docs/courses/LESSON-DAY.md;
  docs/courses/UNIT-PLAN.md ("The section plan: fields, in order", "The rules"); AGENTS.md "Reads and stamps" bullets
  "What a read fails on" and "Layers align up".

Layers align up. If a layer above makes a section or day impossible or wrong, list it under "For the layer above"
with the exact change and evidence; never edit it, and never bend a page quietly to fit.

## Mechanical checks first, and again after your fixes
- `python -X utf8 scripts/dayshape.py report --course health-grades-k-to-2 --verbose` and `... --plans --verbose`: no line may
  name one of your days.
- `python -X utf8 scripts/lesson.py check 2>&1 | grep "courses/health-grades-k-to-2/u02-1/"` for each of your sections: every
  FAIL is a fault to fix in your files (a NOTE is information). Lines only a CSV change can fix go to "Data fixes for
  the lead".

## Check the day engines
For each day: does the day run its engine in substance, not just in names?
1. I1: the block opens with a Warm-up of real retrieval (after Set-up where the engine has one).
2. I2: before students work alone or in pairs, the part the engine names has a `Show:` line from the closed list AND
   the text says what the teacher does with what every child shows (check every board, reteach if fewer than most,
   who joins today's small group). A `Show:` with no move, or a "rotating six heard", is FIRM on these days.
3. I3: On your own meets the engine's floor in minutes, and is real solo work the child can do (a K child alone: a
   drawing, a mark, a sort, a page with pictures), with the teacher's small group named from the last exit.
4. I4: the block ends with an Exit ticket every child answers (before Clean-up), and Tomorrow carries the hand-off.
5. The engine is the right one for the day's goal, parts are in the engine's order, part headings start with role
   words, and the section plan's `## Day N` block agrees with the day (parts, minutes, Show:, engine/run lines).
6. Each day teaches its days.csv goal, its items and exit, sources and pieces, and its hand-offs both ways.

## Check the content (as any final read)
1. Agreement with the unit plan and days.csv; copies of data match word for word.
2. **One adult, about 30 kindergarten children, the course's minutes.** Do the arithmetic for every part (children
   times seconds, set-up, hand-out, transitions). One teacher cannot hear two children at once or run a group unless
   the rest have named work they can do alone. Show the arithmetic for every timing finding.
3. Facts right (science and social studies content, sources as cited), safety (choking-size pieces, scissors, food,
   movement), no child made to disclose family, home or money. Five-year-olds can do it.
4. Keys: check one only where it looks wrong; a key that marks a right answer wrong is FIRM.
5. Exit and check questions, one at a time (the kinds readers missed in the planted-fault test, 2026-12-22): name the line
   of this day or an earlier one that taught each thing the question asks for; when there is none, that is FIRM. Then look
   for its answer in everything students read, hear or keep that day, story and source files too; an answer they can copy is
   FIRM, never SOFT. A thing a step uses that no materials or print line lists is FIRM when the step cannot run without it.

## Severity
FIRM: unsafe; wrong content or fact; a key that marks a right answer wrong or a giveaway on a child's page; a part
that cannot run in its minutes with one adult (arithmetic shown); an invariant missing in substance (I2 without a
real teacher move, I3 below floor or not doable alone, no exit every child answers); the page contradicting itself or
the layers above; a ladder gap; a goal, item or hand-off the page lost; a FAIL line of the checks. Everything else
is SOFT and never fails the read: at most about 4 SOFTs a day and 6 a section.

## No edits
This is the closing read: do not edit any file. Report every FIRM; any FIRM makes STATUS: FAIL.

## Output: two reports per section (no read-hashes footer; the lead adds it), STATUS on line 1 of each
/tmp/hlr-r/final-sec-health-grades-k-to-2-02-1.md for each section plan and pieces, and /tmp/hlr-r/final-days-health-grades-k-to-2-02-1.md for its days:

STATUS: PASS   (or STATUS: FAIL if any FIRM remains unfixed)
Line: section health-grades-k-to-2 2.1   (or: days health-grades-k-to-2 6-13)

One paragraph: what was read and the verdict as found.

| file:line | FIRM or SOFT | kind (engine, content, key, timing, one-adult, handoff, safety, ladder, mechanical, lost, other) | what is wrong | the exact fix |

Counts: N FIRM, M SOFT (days report: per day too).
Items whose printed task or key changed: (ids, or "none")
Data fixes for the lead: (exact CSV row changes, or "none")
For the layer above: (exact changes with evidence, or "none")
For the layers below: (section report only: day faults, or "none")
Checked / not checked: (bullets, briefly)
The read found N FIRM. Fixed and re-checked: (numbered, what changed where; or "none")
Checks after fixes: (FAIL lines, or "clean")

Final message to the lead, under 120 words: STATUS lines, FIRM found and fixed by kind, SOFT counts, changed item ids,
data fixes and layer-above items in one line each,.
