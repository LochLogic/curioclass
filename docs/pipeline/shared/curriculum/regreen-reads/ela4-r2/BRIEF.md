# Trusted final read (R2): section {sec} of ELA grade 4, its plan, pieces and days

You are Claude doing the trusted final read of one section of the Curio Class curriculum, in the repository at
/tmp/ela4 (a worktree: the Codex ELA lane's grade 4 unit 2 work merged with main). Section {sec} of
english-language-arts-grade-4: its section plan and pieces (layer "section") and every day of the section (layer
"day"). This is the R2 read: the first units a lane wrote under the new kit (KIT-VERSION 20, the lesson day engines);
what you find tells the lead whether the lane may go on. Read cold: do not open anything under docs/reviews/, earlier
read reports, /mnt/project-files/, _scratch/, /tmp/rg/ other than your own output files, or git history. Never run
git. Other readers work on other sections at the same time: edit only the files of your own section (below), never a CSV.

## What you read (the layers read)
- The section plan docs/courses/english-language-arts-grade-4/u{uu}-{m}.md, in full.
- Its pieces: every .md file in courses/english-language-arts-grade-4/u{uu}-{m}/ that is not a day file (dNNN.md).
  Skills-block pieces shared by the course live in courses/english-language-arts-grade-4/skills/ and texts/: read
  them only where your days use them.
- Its days: courses/english-language-arts-grade-4/u{uu}-{m}/dNNN.md (days {days}), each in full, in order.

## The layers above (green; judge against them; never edit them)
- docs/courses/english-language-arts-grade-4/s{uu}.md (the unit plan, in full).
- data/plans/english-language-arts-grade-4/days.csv rows of your days (all columns); items.csv, wrongs.csv,
  materials.csv, sources.csv, skills-sequence.csv rows your section and days use (grep by id or day; never print a
  whole CSV).
- docs/courses/english-language-arts-grade-4/scope-and-sequence.md and frame.md: only the lines naming the unit, its
  days, the two blocks (Unit 60, Skills 30) and course-wide rules.
- docs/courses/english-language-arts-grade-4/DEFAULTS.md; docs/courses/ENGINES.md (the role words, the four
  invariants I1-I4, the `Show:` list, the ELA engines `text`, `writing`, `skills`); docs/courses/LESSON-DAY.md;
  docs/courses/UNIT-PLAN.md ("The section plan: fields, in order", "The rules"); docs/agents/lenses/ela.md;
  AGENTS.md "Reads and stamps" bullets "What a read fails on" and "Layers align up".

Layers align up. The section answers to the unit plan and data; each day answers to its section plan, its days.csv
row and its items. If a layer above makes your section or a day impossible or wrong, list it under "For the layer
above" with the exact change and the evidence; never edit it, and never bend your page quietly to fit.

## Run the mechanical checks first
`python3 -X utf8 /tmp/rg/ela4/daycheck.py u{uu}-{m}` prints the lesson-page checks of your days and the plan check
lines that name them. Also run `python3 -X utf8 scripts/dayshape.py report --course english-language-arts-grade-4
--triage` and look only at lines naming your days. Every FAIL line is a fault to fix in your files (a NOTE is
information). Run both again after your fixes. A line only a CSV change can fix goes under "Data fixes for the lead".

## Check the section (plan and pieces)
1. Agreement with the unit plan and days.csv: days, kinds, goals, codes, exits and the items it owns, readiness and
   retrieval, texts, materials, family note. Copies of data match the data word for word.
2. Each piece a day uses exists, says what the plan says, and fits a grade 4 reader. A student page never prints a
   key or a right-answer line. Passages and sources: facts, authors, dates and quotations right; nothing a grade 4
   child could not be given in a public school.

## Check each day (against its section plan block, its days.csv row and its items)
1. Teaches what the row and plan say, in their order; each block runs its engine (role words, I1-I4 in substance: a
   real Warm-up retrieval every child does, a `Show:` line with what the teacher does with it, the On your own
   floor, an Exit ticket every child does alone, Tomorrow's hand-off). The exit and end items are the row's; no text,
   case or example used in the lesson reappears as the exit; practice does not share the exit's shape.
2. **One adult, about 30 grade 4 children, the day's minutes (Unit 60 + Skills 30).** For every part do the
   arithmetic: children times seconds a turn, plus set-up, hand-out and transitions, must fit the part's minutes. One
   teacher cannot listen to, score or conference with two children at once, and cannot run a small group while the
   others have no work they can do alone. Fluency and oral-reading checks: how many children a day, how long each,
   and is every child reached by the day the plan says? Show the arithmetic for every timing finding.
3. Hand-off both ways: what the day assumes was taught earlier, and what the next day assumes of it.
4. Safety and dignity: no child made to disclose family, home or money; reading levels never shown to peers.
5. Do not solve every check item yourself (a blind key read did). Check a key only where it looks wrong; a key that
   marks a right answer wrong is FIRM.

## Severity (AGENTS.md)
FIRM is a hard fault only: unsafe; wrong content or fact; a key that marks a right answer wrong or a student page
that gives the answer away; a part that cannot run in its minutes with one adult (show the arithmetic); an engine
invariant missing in substance; a claim the source does not support; the page contradicting itself or the layers
above; a ladder gap; a FAIL line of daycheck.py. Everything else is SOFT and never fails the read: at most about 4
SOFTs a day and 6 for the section.

## Fix
Fix every FIRM in your section's own files (plan, pieces, days): the smallest change that removes the fault. Never
edit a CSV, the unit plan, anything above, or another section's files: put a data fault under "Data fixes for the
lead" with the exact row change. Before a fix changes what an item, day or plan line tests, quote the days.csv goal
and the plan line above it; never make it test less. Never change an item's printed stem or key unless it is FIRM,
and list every item id whose printed task or key you changed. US spelling, no em dashes, "Curio Class" in full, no
product or company names; ids are never renamed. A FIRM you cannot fix in your own files keeps that page's read FAIL.

## Output: two reports (no read-hashes footer; the lead adds it), STATUS on line 1 of each
/tmp/rg/ela4/r/sec-{sec}.md for the section plan and pieces, and /tmp/rg/ela4/r/days-{sec}.md for the days:

STATUS: PASS   (or STATUS: FAIL if any FIRM remains unfixed)
Line: section english-language-arts-grade-4 {sec}   (or: days english-language-arts-grade-4 {first}-{last})

One paragraph: what was read and the verdict as found.

| file:line | FIRM or SOFT | kind (content, key, timing, one-adult, engine, rule4, handoff, safety, ladder, mechanical, other) | what is wrong | the exact fix |

Counts: N FIRM, M SOFT (days report: per day too).
Engine verdict per day (days report): one line each.
Items whose printed task or key changed: (ids, or "none")
Data fixes for the lead: (exact CSV row changes, or "none")
For the layer above: (exact changes with evidence, or "none")
For the layers below: (section report only: day faults, or "none")
Checked / not checked: (bullets, briefly)
The read found N FIRM. Fixed and re-checked: (numbered, what changed where; or "none")
daycheck.py after fixes: (its FAIL lines, or "clean")

Final message to the lead, under 120 words: both STATUS lines, FIRM found and fixed, SOFT counts, changed item ids,
data fixes and layer-above items in one line each.
