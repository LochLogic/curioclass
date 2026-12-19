# Trusted final read: unit plans {units} of {course} (Arts and Music)

You are Claude doing the TRUSTED FINAL READ of unit plans of the Curio Class curriculum, in the repository at
/home/user/curioclass. A contributor (another model) wrote and passed these plans; your read is the only one that can
turn them green, so be rigorous and independent. Read cold. Do not open anything under docs/reviews/, earlier read
reports, the project's shared files, or git history. Never run git. Other readers work on other units of this course
at the same time: touch only your own unit plan files (docs/courses/{course}/sNN.md for the units listed). Edit files
with the Edit tool; if an edit is refused, stop and report it rather than working around it.

Read each unit as its own read with its own report. Read the shared context once, then the units one at a time.

## The layer read (one home per unit)
- docs/courses/{course}/sNN.md, in full, for each unit NN in: {units}.
- `python -X utf8 scripts/plan_facts.py {course} sNN.md` shows the plan with its facts rendered from data: use it.

## The layers above (green; judge the unit plan against these; NEVER edit them)
- docs/courses/{course}/frame.md: the unit's row and every line naming the unit (seams, models carried, checks,
  safety, cross-subject leans, "For the lead").
- docs/courses/{course}/scope-and-sequence.md: the unit's section, course-level checks, and lines naming it.
- data/plans/{course}/days.csv: the unit's rows, every column. Print them with a short Python csv script.
- The progression rows the unit places: data/progressions/arts.csv (rows named in the unit's skills), one hop along
  `assumes`/`hands_on` where the plan claims a handoff.
- Context, once: docs/courses/arts/APPROACH.md (what an arts unit carries; "Sensitive ground", "Pacing", "Tools,
  supplies and safe use"), docs/courses/arts/STANDARD.md, docs/agents/lenses/arts.md, docs/courses/UNIT-PLAN.md (the
  fields; math-only parts do not apply), docs/pipeline/briefs/plan-arts.md (what the writer was told; its "Settled"
  list binds), AGENTS.md "Reads and stamps" bullets "What a read fails on" and "Layers align up". Standards: grep only
  the ids named, in data/standards/ncas-performance-standards-words.txt.

## Layers align up
Section plans (docs/courses/{course}/uNN-*), days and items are BELOW the unit plan: do not open them except to
confirm a finding, and never fail the unit plan for disagreeing with them (list those under "For the layers below").
If the frame, scope, days.csv or a progression row itself makes the unit plan impossible or wrong, list it under "For
the layer above" with the exact suggested change; never edit those files. A section of over 15 days is not a unit-plan
fault: if the plan proposes breaks, check they follow days.csv and note them under "For the layers below".

## Check each unit plan
1. Agreement with the layers above: day span, sections and their days, kinds, goals, ids and parts per day, assessed
   days, readiness/retrieval days, seams and handoffs, course-level checks, models carried, safety and sensitivity
   controls match the frame, scope and days.csv. The Day list must match days.csv word for word. Day numbers in prose
   match days.csv. Nothing assessed before it is taught; scored work made on an earlier day, after critique and
   revision.
2. The three things are present and sound: the technique (one skill in steps that get harder), two to four works
   studied, and the showing (what, to whom, which day, with a way to take part without performing alone).
3. Works and facts: each work's maker, place, date, purpose and rights line are right. Anything performed for families
   is public domain, openly licensed, a Curio Class original or student-written. A work not public domain or openly
   licensed is described and linked, never copied. Living makers carry "As of <month year>". Check facts you doubt
   with web search (a song's origin and rights, a recording's performer, a composer's dates, a group still active);
   never call something wrong from memory alone. Facts the writer marked "browser check" or "from memory": verify the
   ones a child or family would see, and say which you checked.
4. Sensitive ground (APPROACH): sacred or ceremonial work studied by looking and listening only; traditions learned
   from the community's own teaching or a named practitioner; no accents or stereotypes; content notes where needed;
   no task on a student's own diet, weight or body. Every Cn10 own-life task has an invented or public option beside
   it, marked the same.
5. Each exit and check item: one ask; measures the goal with a new case; kind fits the goal's verb; look-fors never
   judge talent, speed, neatness, effort, identity or a comparison. K to 2 students say the daily line rather than
   write it.
6. Safe use: every hands-on, singing, moving or instrument day has its space, surface, equipment and hazard lines
   (voice care, hearing and volume, movement space, small parts and mouthed instruments for young children). Nothing
   bought is required. The family note has English and Spanish and asks the family's yes for any showing outside
   class.
7. Time fits about 30 children in the day's minutes (40 in K to 8, set-up and clean-up inside); a teacher with no
   prep time can teach it well (show the arithmetic for any FIRM).
8. Run `python -X utf8 scripts/unitplan.py check {course}` and report lines naming your units' sNN.md files.

## Severity (AGENTS.md)
FIRM is a hard fault only: unsafe; wrong content or fact; a rights fault (copyrighted work copied or performed); a
part that cannot run in its minutes (show the arithmetic); a claim the source does not support; the unit plan
contradicting itself or the layers above; a ladder gap; a Cn10 task with no invented or public option; a sensitive
ground rule broken. Verify each FIRM twice against the exact lines. Everything else is SOFT and never fails the read.
List at most about 8 SOFTs per unit.

## Fix
After each read, fix every FIRM in that unit's sNN.md ONLY, the smallest change that removes the fault. Fix a SOFT only
when it is a one-line change in a line you are already editing. US spelling, no em dashes, "Curio Class" in full, no
product or company names, ids never renamed, keep the generated Day list table as generated unless it is wrong
against data. Stay under the word cap. Re-run unitplan.py check: 0 failures on your sNN.md files. If a FIRM cannot be
fixed in the unit plan (it needs a frame, scope, days.csv or row change), that unit's read stays FAIL.

## Output
For each unit, write /tmp/arts-unit-reads/{course}-sNN.md in exactly this shape (never name it stamp-read-*; no
read-hashes footer, the lead adds it). STATUS must be line 1.

STATUS: PASS   (or STATUS: FAIL if any FIRM remains unfixed)
Line: unit {course} NN (trusted final read)

One paragraph: what was read and the verdict as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |

Counts: N FIRM, M SOFT.

For the layer above: (exact suggested changes, or "none")
For the layers below: (short list, or "none")
For the brief: (anything the writer's brief plan-arts.md should say so the next arts course avoids this unit's FIRMs,
or "none")

Checked: (bullets, briefly; name facts verified on the web)

Not checked: section plans, days, items.

The read found N FIRM. Fixed in the unit plan and re-checked: (numbered, what changed where; or "none")
unitplan.py check: 0 failures on sNN.md. Result after fixes: PASS.

Final message to the lead: per unit one line (STATUS, FIRM found/fixed, SOFT, any "For the layer above"), plus the
"For the brief" points merged, under 200 words in all.
