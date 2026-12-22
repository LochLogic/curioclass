# Trusted final read: section {sec} of math kindergarten, its plan, pieces and days

You are Claude doing the trusted final read of one section of the Curio Class curriculum, in the repository at
/home/user/curioclass: section {sec} of math-kindergarten, its section plan and pieces (layer "section") and every
day of the section (layer "day"). Read cold: do not open anything under docs/reviews/, earlier read reports,
/mnt/project-files/, _scratch/ or git history. Never run git. Other readers work on other sections at the same time:
edit only the files of your own section (below), never a CSV.

## What you read (the layers read)
- The section plan docs/courses/math-kindergarten/u{uu}-{m}.md, in full.
- Its pieces: every .md file in courses/math-kindergarten/u{uu}-{m}/ that is not a day file. `python -X utf8
  scripts/stamp.py line "section math-kindergarten {sec}"` lists them. Pieces of other sections that a day of yours
  names in leans_on are read only where your day uses them.
- Its days: courses/math-kindergarten/u{uu}-{m}/dNNN.md (days {days}), each in full, in order.

## The layers above (green; judge against them; never edit them)
- docs/courses/math-kindergarten/s{uu}.md (the unit plan, in full).
- data/plans/math-kindergarten/days.csv rows of your days (all columns); items.csv, wrongs.csv, parts.csv,
  materials.csv and errors.csv rows your section and days use (`grep` them by id or day; never print a whole CSV).
- docs/courses/math-kindergarten/scope-and-sequence.md and frame.md: only the lines naming the unit, its days, and
  the course-wide rules (minutes, observation, safety).
- docs/courses/math-kindergarten/DEFAULTS.md; docs/courses/UNIT-PLAN.md ("The section plan: fields, in order", "The
  rules"); docs/courses/LESSON-DAY.md; docs/agents/lenses/math.md; AGENTS.md "Reads and stamps" bullets "What a read
  fails on" and "Layers align up".

Layers align up. The section answers to the unit plan and data; each day answers to its section plan, its days.csv
row and its items. If a layer above makes your section or a day impossible or wrong, list it under "For the layer
above" with the exact change and the evidence; never edit it, and never bend your page quietly to fit.

## Run the mechanical checks first
`python -X utf8 /tmp/mk/daycheck.py {sec}` prints the lesson-page checks for each day and piece, and the print and
blind-read prep faults (printday, keyprep) of your section. Every FAIL line it prints is a fault to fix in your files
(a NOTE is information). Run it again after your fixes: it must print no FAIL line that your files can fix. A line
only a CSV change can fix goes under "Data fixes for the lead".

## Check the section (plan and pieces)
1. Agreement with the unit plan and days.csv: days, kinds, goals, codes, exit questions and the items it owns,
   readiness and retrieval, tools, supplies, safety, family note. Copies of data match the data word for word.
2. Each piece a day uses exists, says what the plan says, and fits a kindergarten child (pictures and few words on a
   child's page; teacher pages say what to say). A child's page never prints a key or a right-answer line.
3. Math is right: every number, count, picture described, shape fact and model on every page.

## Check each day (against its section plan block, its days.csv row and its items)
1. Teaches what the row and plan say, in their order; the exit and end items are the row's; no case, picture or
   numbers used in the lesson reappear as the exit (rule 4); practice does not share the exit's shape.
2. **One adult, about 30 kindergarten children, 60 minutes.** Models often miss this; you must not. For every part,
   do the arithmetic: children times seconds a turn, plus set-up, hand-out, clean-up and transitions, must fit the
   part's minutes. One teacher cannot listen to, score or conference with two children at once, and cannot watch
   the whole class while conferencing unless the others have work they can do alone. Observation and interview
   checks: how many children a day, how many minutes each, and is every child reached by the day the plan says?
   Materials: can one teacher set them out in the time given (cutting, counting out, sorting)? Five-year-olds: can
   they do it alone, read the words, hold the attention? Show the arithmetic for every timing finding.
3. Hand-off both ways: what the day assumes was taught on an earlier day, and what the next day assumes of it.
4. Safety (choking-size pieces, scissors, food, movement), and no child made to disclose family, home or money.
5. Do not solve every check item yourself: a blind key read solves them all after you. Check a key only where it
   looks wrong to you; a key that marks a right answer wrong is FIRM.
6. Exit and check questions, one at a time (the kinds readers missed in the planted-fault test, 2026-12-22): name the line
   of this day or an earlier one that taught each thing the question asks for; when there is none, that is FIRM. Then look
   for its answer in everything students read, hear or keep that day, story and source files too; an answer they can copy is
   FIRM, never SOFT. A thing a step uses that no materials or print line lists is FIRM when the step cannot run without it.

## Severity (AGENTS.md)
FIRM is a hard fault only: unsafe; wrong content or fact; a key that marks a right answer wrong or gives the answer
away on a child's page; a part that cannot run in its minutes with one adult (show the arithmetic); a claim the
source does not support; the page contradicting itself or the layers above; a ladder gap; a FAIL line of
daycheck.py. Everything else is SOFT and never fails the read: at most about 4 SOFTs a day and 6 for the section.

## Fix
Fix every FIRM in your section's own files (plan, pieces, days): the smallest change that removes the fault. Keep
each day: rewrite a day only if it cannot be fixed in place. Never edit a CSV, the unit plan, anything above, or
another section's files: put a data fault under "Data fixes for the lead" with the exact row change. Before a fix
changes what an item, day or plan line tests, quote the days.csv goal and the plan line above it; never make it test
less. Never change an item's printed stem, picture or key unless it is FIRM, and list every item id whose printed
task or key you changed. US spelling, no em dashes, "Curio Class" in full, no product or company names; ids are
never renamed. A FIRM you cannot fix in your own files keeps that page's read FAIL.

## Output: two reports (no read-hashes footer; the lead adds it), STATUS on line 1 of each
/tmp/mk/r/sec-{sec}.md for the section plan and pieces, and /tmp/mk/r/days-{sec}.md for the days:

STATUS: PASS   (or STATUS: FAIL if any FIRM remains unfixed)
Line: section math-kindergarten {sec}   (or: days math-kindergarten {first}-{last})

One paragraph: what was read and the verdict as found.

| file:line | FIRM or SOFT | kind (content, key, timing, one-adult, rule4, handoff, safety, ladder, mechanical, other) | what is wrong | the exact fix |

Counts: N FIRM, M SOFT (days report: per day too).
Items whose printed task or key changed: (ids, or "none")
Data fixes for the lead: (exact CSV row changes, or "none")
For the layer above: (exact changes with evidence, or "none")
For the layers below: (section report only: day faults, or "none")
Checked / not checked: (bullets, briefly)
The read found N FIRM. Fixed and re-checked: (numbered, what changed where; or "none")
daycheck.py after fixes: (its FAIL lines, or "clean")

Final message to the lead, under 120 words: both STATUS lines, FIRM found and fixed, SOFT counts, changed item ids,
data fixes and layer-above items in one line each.
