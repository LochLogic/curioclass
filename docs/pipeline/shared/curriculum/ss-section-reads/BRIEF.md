# Trusted final read: section plans of unit {unit} of {course} (social studies)

You are Claude doing the trusted final read of the section plans of one unit of the Curio Class curriculum, in the
repository at /home/user/curioclass. Read cold. Do not open anything under docs/reviews/, earlier read reports, the
project's shared files, or git history. Never run git. Other readers work on other units at the same time: touch only
the files of your own sections (below).

## The layer read (one home per section)
For each section N.M of unit {unit} (the `unit` column of days.csv for the unit's days; files
docs/courses/{course}/uNN-M.md): the section plan, in full, AND its pieces: every .md file in
courses/{course}/uNN-M/ that is NOT a day file (day files are dNNN.md; they are BELOW and not read). Pieces are the
cards, read-alouds, records, keys, family notes, openers and readiness pages the days use. List them with
`python scripts/stamp.py line "section {course} N.M"` (it prints every file of the node).

## The layers above (judge against these; they are green and are NOT edited)
- docs/courses/{course}/sNN.md (the unit plan, in full): its checks, items, errors, tools, safety, sensitivity,
  family note, Day list and which section owns what.
- data/plans/{course}/days.csv: the unit's rows (all columns). data/plans/{course}/items.csv, parts.csv,
  wrongs.csv, materials.csv rows for the unit where a section plan or piece claims them (rows are data the plan
  tables are built from; a table between `<!-- gen:NAME -->` markers is generated and never hand-edited).
- docs/courses/{course}/scope-and-sequence.md and frame.md: only the lines naming the unit or its days, and the
  course-level safety, sensitivity and source rules.
- docs/courses/{course}/DEFAULTS.md; docs/courses/UNIT-PLAN.md ("The section plan: fields, in order", "The rules",
  "Length"); docs/agents/lenses/social-studies.md if present; AGENTS.md "Reads and stamps" bullets "What a read
  fails on" and "Layers align up".
- Progression rows the sections place: data/progressions/social-studies.csv (rows named in days.csv skills).

## Layers align up
Day files (courses/{course}/uNN-M/dNNN.md) are BELOW: do not open them except to confirm a finding, and never fail a
section for disagreeing with them (list under "For the layers below"). If the unit plan, days.csv, items or the
scope make a section impossible or wrong, list it under "For the layer above" with the exact change; never edit those
files.

## Check each section
1. Agreement with the unit plan and days.csv: the section's days, kinds, goals, codes, assessed days, exit
   questions and items it owns, readiness and retrieval, tools, supplies, safety and sensitivity controls, family
   note. Copies of data must match the data word for word.
2. The pieces: each piece a day of the section uses exists, says what the plan says, is right for the grade (reading
   level for a K-2 child read-aloud vs a child page), and matches its key. Read-alouds and cards: facts, names,
   places, dates and pictures described are right and sourced (a named source or "source to check"); invented
   people and places are marked as invented; real people and cultures are shown respectfully and accurately. Use
   web search sparingly, only for a fact you genuinely doubt.
3. Each exit and check item (plan or piece): one ask; measures the goal with a new case; not given away by its stem,
   picture or caption; kind matches the goal's verb; assessed only after it is taught; the key scores it fairly
   (every right answer credited).
4. Safety and sensitivity: physical activities, materials (choking, scissors), outdoor or community work, family and
   personal questions (no child is made to disclose family, home, money, religion or immigration status), photos of
   children, contested history at the grade's level.
5. Time fits about 30 children in each day's minutes; a teacher with no prep time can run it from the plan and pieces.
6. Run `python -X utf8 scripts/unitplan.py check {course}` and `python -X utf8 scripts/plan.py check {course}`
   (report only lines naming your section files) and, after any fix,
   `python -X utf8 scripts/gate.py --course {course}` (a baseline is stored; it must report no NEW failing lines; a
   NEW "day N changed upstream" line means a signed-off day prints what you changed: revert that change and list it
   for the layers below).

## Severity (AGENTS.md)
FIRM is a hard fault only: unsafe; wrong content or fact; a key that marks a right answer wrong or gives an answer
away; a part that cannot run in its minutes (show the arithmetic); a claim the source does not support; the section
contradicting itself or the layers above; a ladder gap. Everything else is SOFT and never fails the read. At most
about 6 SOFTs per section.

## Fix
After each section's read, fix every FIRM in that section's plan or pieces ONLY, the smallest change that removes the
fault. Never edit day files, items.csv or other data, unit plans or anything above. Never change an item's stem,
picture or key in a piece unless it is FIRM (a changed item goes back to a blind key reader later; list every item id
whose printed task or key you changed). US spelling, no em dashes, "Curio Class" in full, no product or company
names. Ids are never renamed. If a FIRM cannot be fixed in the section (it needs a change above), that section's
read stays FAIL.

## Output
One report per section: /tmp/ss-sec/{course}-uNN-M.md, exactly this shape (no read-hashes footer; the lead adds it).
STATUS must be line 1.

STATUS: PASS   (or STATUS: FAIL if any FIRM remains unfixed)
Line: section {course} N.M (trusted final read)

One paragraph: what was read (plan and pieces) and the verdict as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |

Counts: N FIRM, M SOFT.

Items whose printed task or key changed: (ids, or "none")
For the layer above: (exact suggested changes, or "none")
For the layers below: (short list, or "none")

Checked: (bullets, briefly)
Not checked: day files.

The read found N FIRM. Fixed and re-checked: (numbered, what changed where; or "none")
Checks: unitplan.py, plan.py and gate.py results. Result after fixes: PASS.

Final message to the lead: one line per section (STATUS, FIRM found/fixed, SOFT, changed item ids, any "For the
layer above"), under 150 words in all.
