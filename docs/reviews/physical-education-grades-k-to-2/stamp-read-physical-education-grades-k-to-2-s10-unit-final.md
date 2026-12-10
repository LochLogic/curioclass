STATUS: FAIL
Line: unit physical-education-grades-k-to-2 10

Read s10.md in full with its plan_facts output, against the frame's unit 10 row, its seams, handoffs, course-level checks and safety lines, the scope and sequence's unit 10 section, assessment pattern and shorter path, the days.csv rows for days 102 to 112, and the progression rows g1-send-receive and g1-kind-teammates with their assumes and hands_on. The plan is sound: the day list matches days.csv word for word, retrieval rows and days match, the baseline on day 102 and the check repeat the toss cue, the cue card goes away before day 109, the skill moves from a floor mark to changing distance and targets to the pair target game, safety and sensitivity controls match the frame, and every timed day adds to 30 minutes. As found, one FIRM: the check table added scored roll and catch items (items 3 and 4, codes ~SHAPE.S1.2.7 and ~SHAPE.S1.2.8) on days 110 and 111, which neither the frame's check (toss three of five, foot prompt, conduct) nor the days.csv codes for those days place, and day 112 grouped children on those marks. Fixed in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:52-53, 59-60 (as found); 44; 95 | FIRM | contradicts layers above (codes on check days) | Items 3 (roll, ~SHAPE.S1.2.7) and 4 (catch, ~SHAPE.S1.2.8) were scored on days 110 and 111; days.csv codes for 110 and 111 are ~S1.2.9, S3.2.1, S3.2.2, S3.2.5 only and the frame's check names no roll or catch task. Day 109's record and day 112's D and E stations rested on those marks. | Deleted the four item rows; line 44 now retains "each child's conduct" on day 109 (not "later roll, catch and conduct"); line 95 drops the D and E stations. Done. |
| s10.md:50-59 | SOFT | wording | Item numbers now run 1, 2, 5, 6, 7 (left unrenumbered so section references to items 5 to 7 hold). | Renumber at the next section rewrite if wanted. |
| s10.md:83-84 | SOFT | register | Error letters D and E are no longer met by a check item or the respond day. | Keep as practice feedback letters, or drop at the next rewrite. |
| s10.md:91 | SOFT | time (tight) | Five tosses with a catch and roll-back in 24 seconds is about 5 seconds a send; a missed toss eats the margin. | Stage two balls at the mark. |
| s10.md:46 | SOFT | time (tight) | Day 109's 30 seconds a child holds a catch, a face named, a cheer, a roll, a toss, a second face and the short-ball prompt; cue recall from the goal map is not in the list. | Name the cue recall in the sequence or drop the second face. |
| s10.md:95 | SOFT | layers above (loose) | Day 112's face-clue (F) and cheer (G) stations go beyond days.csv's "step, swing low or a kind word" and its codes (~S1.2.9, S3.2.5). | Fold F and G into the kind-word station. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below: the section plan u10-*.md and any day pages that name items 3 and 4 (roll and catch) as check items, or day 112 stations for D and E, should drop them; day 109 records conduct only.

Checked:
- Day list against days.csv (verbatim, by script); span, kinds, codes, skills, retrieves, assessed days.
- Frame row, handoffs (K units 1, 3, 5; unit 16, 17, 19), mid-year and year-end checks (123, 124, 148, 149), SEL seam.
- Scope section, assessment pattern, 64-session and 10-days-short folds (104, 105, 108).
- Skill arc, first try watched, cue card away before day 109, baseline repeated at the check.
- Items: one ask, look-fors, two samples, taught before assessed; new face cards.
- Minutes on days 109, 110, 111, 112 (each sums to 30; 3 groups x 3 minutes = 9 focus minutes).
- Safety (faces, lanes, retrieval, heat, wet floors, small room), sensitivity, APPROACH fields, family note in two languages, sources.
- unitplan.py check: PASS on s10.md before and after.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Field 5: removed the roll and catch item rows on days 110 and 111; day 109's carried record is conduct only; day 112 respond stations no longer group on D and E.
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:10": {"docs/courses/physical-education-grades-k-to-2/s10.md": "139ebfe0f6d1d705"}} -->
