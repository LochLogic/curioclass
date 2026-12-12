STATUS: FAIL
Line: unit physical-education-grades-9-to-12 14

I read docs/courses/physical-education-grades-9-to-12/s14.md in full, with its plan_facts render. I judged it against the frame's unit 14 row and every frame line that names unit 14 (Space and Required access, Paper path, Safety read, Models carried, Seams, course-level checks, Readiness and retrieval), the scope's unit 14 section, the short path and course-level checks, days.csv days 174 to 188 (and days 161, 202, 242 and 256, which the plan cites), and the progression rows g11-training-form and g11-train-by-effort, one hop along assumes (g10-stretch-technique, g10-skill-fitness-training, g10-mixed-plan, g10-rest) and hands_on (g12-fitness-technique, g12-own-program). The unit plan agrees with the layers above:
- Days 175 to 187, kinds (U3 F1 A6 C2 R1), codes, the day list, retrieval on 176, the ~S3.12.2 conduct review on 185 only, and the short-path and fold-in days all match.
- The cue card is withdrawn on 182, before the check. The baseline is taken on 175 at the student's hardest station and repeated on the check.
- The item keys are right: 26 x 6 = 156, above 144; 23 x 6 = 138, inside 126 to 150.
- Body weight and bands only, with no maximal lift. Mats or a standing option, no plyometrics, heart and breathing conditions on felt effort, private records, wet-weather and room-with-nothing versions.

I found one FIRM. Field 4 said a late elective is served by "the course's day 161 provision". Day 161's check covers only unit 13's rows, so this unit's grade 10 rows (g10-stretch-technique, g10-mixed-plan, g10-rest) were claimed as covered when they were not. The verdict as found is FAIL. After the fix it is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s14.md:22 | FIRM | claim the source does not support | "For a late elective use the course's day 161 provision." Day 161's readiness check (days.csv) covers only day 162's rows. The frame's rule turns this unit's day 176 retrieval into a readiness check for a grade 11 elective taken in grade 12, and days.csv places none | Fixed: the line now says the frame turns the retrieval into a readiness check, that day 161 covers only unit 13's rows and that days.csv places none yet, and that until then the day 176 prompts are that student's before-teaching evidence, with the repair. The placement goes to the layer above |
| s14.md:3 | SOFT | wording | "the course meets about 2 a week" while the frame sets 2.5 on average | "about 2 or 3 a week" |
| s14.md:63, 151 | SOFT | time | No set-up or clean-up minutes on teaching, check or respond days, though bands and mats are in use (the frame budgets about 4 minutes) | Take 2 minutes from instant activity and 2 from focus, or say that set-up runs inside the instant activity |
| s14.md:44 | SOFT | item guide | Look-fors are merged into the "Met" sample. Item 6's met sample is one specific line, though other correct lines fit (3 minutes at a slower, moderate pace) | Add "Look for: work eased to moderate, easy recovery kept" before the sample |
| s14.md:132 | SOFT | exit | Day 177's exit picks one of three effort-scale words, so a student can pass by guessing | Ask for the zone and one reason tied to the goal |
| s14.md:41 | SOFT | source | The "about 30 seconds" static hold has no source and is not marked "from memory" | Add "(from memory; source to check)" |
| s14.md:164 | SOFT | conduct | Item 9 is scored from the day 184 record with no private cue and retry before scoring (s13 gives both) | Record sharing on 183 as well, with a private cue before 184 |

Counts: 1 FIRM, 6 SOFT.

For the layer above: in data/plans/physical-education-grades-9-to-12/days.csv, add to day 174's note: "For a grade 11 elective taken in grade 12: plus the next unit's readiness check (10 minutes) on g10-stretch-technique, g10-mixed-plan and g10-rest (grade 10 units 7 and 8), in the last ten minutes." In scope-and-sequence.md, "Leave-out bridges", change "A grade 11 elective taken in grade 12 gets the note on day 161" to name day 174 too. The same gap likely holds for units 15 to 18's grade 10 retrieval rows. Owner call: day 174's respond minutes (s13) would give up 10 minutes.
For the layers below: none. There is no u14 section file, and unitplan.py names no lines for unit 14's layer below.

Checked:
- The header's days, school days, weeks and kind counts.
- Codes against days.csv, and the owner units against the frame.
- Field 4: the retrieval rows and the day 176 repair.
- Field 5: one ask per item; new fictional cases on each day; taught before assessed (179, 180, 177 to 178); keys recomputed; the clock 4+6+12+15+5+3 = 45, three groups x (4+1) minutes, writers' 6 minutes for 4 lines, 29 active minutes; the 35-minute version adds to 35, with 18 moving minutes.
- Teaching day 5+5+27+5+3 = 45. Baseline 6 x 2.5 = 15 minutes. Respond 5+5+27+5+3 = 45.
- Handoffs to 188, 198/199, 202, 238/239, 242 and 256. Short path 178, 181 and 183 dropped; 178 and 181 folded.
- Safety, heat, wet-weather, room-with-nothing, injury and body-talk controls. Family note in English and Spanish. Sources. APPROACH fields. unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s14.md field 4 (line 22): the false claim that day 161's provision covers unit 14 is replaced by an honest line. It names the frame rule and the missing days.csv placement, and keeps the day 176 prompts and repair as the before-teaching evidence.
unitplan.py check: 0 failures on s14.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-9-to-12:14": {"docs/courses/physical-education-grades-9-to-12/s14.md": "d3dba6787d736514"}} -->
