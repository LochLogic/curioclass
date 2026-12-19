<!-- role:final -->
# Trusted final read: unit plans {units} of {course} ({subjname})

You are Claude doing the trusted final read of unit plans of the Curio Class curriculum, in the repository at
/home/user/curioclass. Read cold. Do not open anything under docs/reviews/, earlier read reports, the project's shared
files, or git history. Never run git. Other readers work on other units at the same time: touch only your own unit
plan files (docs/courses/{course}/sNN.md for the units listed).
<!-- /role -->
<!-- role:read -->
# Contributor read: unit plans {units} of {course} ({subjname})

You read unit plans of the Curio Class curriculum that you or another contributor wrote, before the trusted final
read (CONTRIBUTING.md, "Course chain work"). Read cold, as a stranger would: the plan, the layers above and the
context below only. Do not open docs/reviews/ or earlier read reports. Touch only the unit plan files you read
(docs/courses/{course}/sNN.md for the units listed). Your passing read makes the unit ready for its final read; it
never turns it green.
<!-- /role -->

Read each unit as its own read with its own report. Read the shared context once, then the units one at a time.

## The layer read (one home per unit)
- docs/courses/{course}/sNN.md, in full, for each unit NN in: {units}. Read it with its facts from data:
  `python -X utf8 scripts/plan_facts.py {course} sNN.md`.

## The layers above (judge the unit plan against these; they are green and are NOT edited)
- docs/courses/{course}/frame.md: the unit's row and every line naming the unit (seams, checks, safety, cross-subject).
- docs/courses/{course}/scope-and-sequence.md: the unit's section, course-level checks, and lines naming it.
- data/plans/{course}/days.csv: the unit's rows (scope columns, with tools, supplies and safety where the file has
  them). Print them with a short Python csv script.
- The progression rows the unit places: {progression} (rows named in the unit's skills), one hop along
  `assumes`/`hands_on` where the plan claims a handoff.
- Context, once: {rubric} (skim the parts that bind unit plans), {lens}, {approach_ctx}docs/courses/UNIT-PLAN.md
  (the fields), docs/courses/{course}/DEFAULTS.md if present,
  AGENTS.md "Reads and stamps" bullets "What a read fails on" and "Layers align up". Standards: grep only the codes
  named, in {standards}.

## Layers align up
Section plans (docs/courses/{course}/uNN-*.md), days and items are BELOW the unit plan: do not open them except to
confirm a finding, and never fail the unit plan for disagreeing with them (list such disagreements under "For the
layers below"). If the frame, scope, days.csv or a progression row itself makes the unit plan impossible or wrong,
list it under "For the layer above" with the exact suggested change; never edit those files.

## Check each unit plan
1. Agreement with the layers above: day span, sections and their days, kinds, goals, skills and codes per day,
   assessed days, readiness/retrieval days, seams and handoffs, course-level checks, and safety and sensitivity
   controls ({controls}) match the frame, scope and days.csv. Mechanical fields filled from data must match the data.
   The day list is copied word for word from days.csv.
2. {arc}
3. Each exit and check item: one ask; measures the goal with a new case (no stem, picture or caption gives it away;
   not passable by elimination; kind matches the goal's verb); assessed only after it is taught; every teacher-judged
   item has look-fors and two sample answers.
4. {facts} are right; every fact has a named source or "source to check". Use web search sparingly, only for a fact
   you genuinely doubt.
5. Time fits about 30 children in the day's minutes (show the arithmetic where it is tight); as a teacher with no prep
   time the unit can be taught well; the end test fits its minutes.
6. {carries_check}
7. The grade below (skip in the lowest grade or band): for each skill the unit assumes from an earlier grade (its
   readiness check, retrieval rows and `assumes` links), open the earlier grade's unit plan that teaches it, found by
   the progression row or days.csv `retrieves`, and check it is taught there to the depth this unit leans on. A skill
   this unit teaches again from scratch, or leans on with no earlier unit teaching it, goes under "For the layer
   above" naming both units; it is FIRM only as a ladder gap (no grade teaches it). Never edit the earlier unit.
8. Run `python -X utf8 scripts/unitplan.py check {course}` and report lines naming your units' sNN.md files (lines
   naming uNN-*.md section files are the layer below: list them for the layers below, do not fix them).

## Severity (AGENTS.md)
FIRM is a hard fault only: unsafe; wrong content or fact; a part that cannot run in its minutes (show the arithmetic);
a claim the source does not support; the unit plan contradicting itself or the layers above; a ladder gap. Everything
else (a weaker exit, wording, taste) is SOFT and never fails the read. List at most about 8 SOFTs per unit.

Common FIRMs in unit plans so far (docs/pipeline/FINAL-READS.md): the day list drifted from days.csv; items owned by the
wrong section; end tests that do not fit their minutes; readiness checks the frame does not place; a false "defaults
or lens missing" line.

## Fix
After each read, fix every FIRM in that unit's sNN.md ONLY, the smallest change that removes the fault. Fix a SOFT only
when it is a one-line change in a line you are already editing. US spelling, no em dashes, "Curio Class" in full, no
product or company names. Ids are never renamed. Re-run unitplan.py check: 0 failures on your sNN.md files. If a FIRM
cannot be fixed in the unit plan (it needs a frame, scope, days.csv or row change), that unit's read stays FAIL.

## Output
<!-- role:final -->
For each unit, write {outdir}/{course}-sNN.md in exactly this shape (no read-hashes footer; the lead adds it and files
it with `stamp.py accept --final`). STATUS must be line 1.
<!-- /role -->
<!-- role:read -->
For each unit, write the report outside the repository (for example ../reads/{course}-sNN-unit.md), in exactly this
shape, STATUS on line 1, ending with the `<!-- read-hashes ... -->` line that
`python -X utf8 scripts/stamp.py line "unit {course} NN"` prints after your last edit. File it with
`python -X utf8 scripts/stamp.py accept <report> --reader <your name>`. Never pass `--final`, never edit stamps.csv
by hand.
<!-- /role -->

STATUS: PASS   (or STATUS: FAIL if any FIRM remains unfixed)
Line: unit {course} NN

One paragraph: what was read and the verdict as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |

Counts: N FIRM, M SOFT.

For the layer above: (exact suggested changes, or "none")
For the layers below: (short list, or "none")

Checked: (bullets, briefly)

Not checked: section plans, days, items.

The read found N FIRM. Fixed in the unit plan and re-checked: (numbered, what changed where; or "none")
unitplan.py check: 0 failures on sNN.md. Result after fixes: PASS.

Final message: per unit one line (STATUS, FIRM found/fixed, SOFT, any "For the layer above"), under 150 words in all.

Never open (data/homes.csv kinds never-touch, state, blind; scripts/homes.py briefs keeps this line): .claude/, docs/Return/, Gemini/, Gemini.*, data/media-manifest.txt, data/docs-manifest.txt, any path containing ela-6, docs/reviews/*reconcile*.
