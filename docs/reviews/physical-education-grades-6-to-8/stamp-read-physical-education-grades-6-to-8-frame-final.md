STATUS: PASS
Line: frame physical-education-grades-6-to-8 (trusted final read)

I read docs/courses/physical-education-grades-6-to-8/frame.md in full, cold, against the layers above it: the course's frames.csv and course-list.csv rows, all 58 grade 6 to 8 rows in data/progressions/physical-education.csv (with one hop to the grade 3 to 5 rows they assume and the grade 9 and 10 rows they hand on to), the edges file, the PE lens, STANDARD.md, APPROACH.md, AGENTS.md and shape-pe-2024.txt. As I found it, the frame failed on three safety-control mismatches with the progression rows' notes. First, g8-outdoor-form and g8-outdoor-safety allow climbing only as a low traverse, but the frame allowed any climbing on the school's wall with its staff (unit 20 and Required access). Second, the same rows say paddling strokes are practiced on dry land only, but the frame said "paddling strokes on land first", which implies water later. Third, the teacher note on g6-rules-safe ("the buddy rule and what to do near water") was not carried into unit 1. Everything else holds: the structure, the arithmetic, the ladder, the standard codes and the cross-subject leans. I fixed all three with small edits in frame.md, and the read is now PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:320 (unit 20, What students learn and teacher notes), frame.md:122 (Required access) | FIRM | safety control vs row notes | g8-outdoor-form and g8-outdoor-safety allow only "a low traverse ... on the school's own equipment with its trained staff". The frame allowed climbing generally with staff ("no climbing above a low traverse height without them", which implies higher climbing with them). | Limit every climbing mention to a low traverse (see Fixed 1). |
| frame.md:320 (unit 20, What students learn) | FIRM | safety control vs row notes | "paddling strokes on land first" contradicts the rows' "Paddling strokes are practiced on dry land only." | "paddling strokes on dry land only" |
| frame.md:301 (unit 1, What students learn) | FIRM | row notes not carried | The g6-rules-safe teacher note "The buddy rule and what to do near water" is part of the row, but unit 1 named only the throwing direction, equipment checks and water in warm weather. | Add "the buddy rule and what to do near water" to the S3.8.7 list. |
| frame.md:269 to 270 (Handed on, g7-fitt-principles and g7-effort-aerobic rows) | SOFT | internal consistency | "Two grades on: readiness in grade 9" conflicts with the frame's own one-hop rule (Readiness and retrieval): g8-fitness-test-track and g8-tech-judge assume these rows in grade 8 unit 15, so grade 9 would be retrieval. The 9 to 12 frame says readiness, so this is that frame's call. | "Used in grade 8 unit 15 (one hop): the 9 to 12 frame gives a readiness check in unit 1" |
| frame.md:318 (unit 18) and For the lead 2 | SOFT | stale fact | "the calendar file shows the even run (unit 15 on days 1 to 12)" is no longer true. data/plans/calendar.csv now shows unit 15 on days 1 to 10 (school days 2 to 15) and its held days 47 and 48 (school days 70 to 72). | Drop the clause, or say "the calendar shows the split". |
| frame.md:315 (unit 15) | SOFT | week reference | "10 in weeks 1 to 4" does not match the calendar: course days 1 to 10 fall in weeks 1 to 3 (school days 2 to 15). | "weeks 1 to 3" |
| frame.md:302 (unit 2) | SOFT | content precision | The health-related parts are given as "endurance, strength, flexibility". The usual list splits cardiorespiratory endurance from muscular strength and endurance, and also names body composition (which the course rightly never measures). | "(cardiorespiratory endurance, muscular strength and endurance, flexibility; body composition named, never measured)" |
| frame.md:307, 310, 315 (units 7, 10, 15) | SOFT | cue consistency | Three baseline cues are not among the unit's own listed cues: "eyes on contact" (unit 7), "steady breath" (unit 10) and "steady pace" (unit 15). | Add each to its unit's Cues, or use a listed cue. |
| frame.md:319 to 321 (units 19, 20, 21 Why) | SOFT | season wording | "in spring when fields are usable", "Late spring for weather" and "Before summer" sit in weeks 16 to 20, 21 to 25 and 25 to 27 of a 32-week year (calendar positions, not dates). | Say "in the spring half" or drop the season. |
| frame.md:318 (unit 18 Why) | SOFT | precision | "the leadership, the year's S3 owned code" is wrong because grade 8 owns two S3 codes, S3.8.10 and S3.8.5 (unit 22). | "one of the year's two S3 owned codes" |
| frame.md:309 (unit 9 cost) | SOFT | cost | Unit 9 borrows sticks "from unit 16's list", but unit 16 is a year later, so a school starting from nothing has no sticks in grade 7. | Say pool noodles in grade 7 unless the school has sticks. |

Counts: 3 FIRM, 8 SOFT.

For the layer above: none

For the layers below:
- The 9 to 12 frame treats g7-fitt-principles and g7-effort-aerobic as readiness in grade 9. Under the one-hop rule they were last used in grade 8 unit 15, so grade 9 is retrieval. This is for that frame's read.
- The unit 20 plan and the safety read must keep climbing to a low traverse and paddling to dry land only.
- The unit 1 plan names the buddy rule and what to do near water.

Checked:
- frames.csv: 22 units, 288 days, 45 minutes, 3 sessions a week, 96 weeks, year term. Pins 50:77, 96:160, 146:237, 192:320 and 242:394 match the check days in the frame (school days 76 and 77 in weeks 16 for grades 6 and 7, 73 and 74 in week 15 for grade 8, 157 and 159 in week 32, respond days on 79, 76 and 160).
- Unit days: grade 6 13+11+12+12+14+14+14=90, grade 7 12+12+12+12+14+13+15=90, grade 8 12+15+13+8+12+12+7+11=90. Plus 6 course-level days a year, 288 in all.
- Mid-year checks: units before them add to 48 in each grade. Unit 15's split: days 1 to 10, held days 47 and 48, unit 16 on 11 to 25, unit 17 on 26 to 38, unit 18 on 39 to 46. This matches calendar.csv.
- Check-day rule: 1 check day for units of 11 days or fewer (units 2, 18, 21, 22) and for unit 15, 2 for every other unit. Every unit has 1 respond day. That gives about 70 teaching days a year and about 31 droppable days in grade 8.
- Placement: 58 rows owned (18, 20, 20), each placed in exactly one unit. All 61 span-8 codes are owned exactly once, and every unit's Owned standards column matches its rows' non-`~` codes. The grade outcome code lists add up (20+22+19=61). `~` codes are described as begun toward or used, never claimed in full.
- No intra-grade assumes. Every pre-band assume appears in Seams, with grade 3 to 5 unit numbers checked against that frame. The readiness and retrieval claims hold: g4-pulse-body and g4-reasons-strengths are assumed by grade 5 rows. g5-conflict-solve and g5-review-experiences are used by grade 6 rows. g4-object-ideas, g3-stay-safe-own, g5-food-drink, g5-water-skills and g4-world-activities have no intervening use. The inside-band and handed-on tables match assumes, hands_on and the edges file.
- Models carried: origins match the rows' model_out, and the units where each is used again match the rows' model_in.
- Each row's teacher notes are carried into its unit, apart from the 3 FIRMs, now fixed.
- Costs: grade 6 $315, grade 7 $65, grade 8 $365, $745 in all.
- Cross-subject leans: math grade 6 unit 2 (days 19 to 39, holds 6.RP.A.3) ends on school day 39, the day unit 3 opens. 6.EE.C.9 is in math grade 6 unit 6 (days 96 to 117). MS-LS1-3 and MS-LS1-7 are in science grade 7 unit 3. ss4-regional-cultures is in social studies grade 4 unit 7. Dance 6 to 8 unit 8 is in grade 7. Health outcomes 3, 4 and 6 are in health STANDARD.md.
- Facts checked from knowledge: SHAPE America's 225 minutes a week for middle school; kolo on UNESCO's list in 2017 (01270); the capoeira circle in 2014 (00892); Naadam in 2010 (00395) with its three games; cumbia's Caribbean-coast roots; reach, throw, don't go; life jacket fit; the heart-rate count.
- No em dashes, no product names, US spelling ("Centre" appears only in a proper name).
- frame.py check: 0 failures for this course, before and after the fixes.

Not checked: scope and sequence, days.csv, unit plans, days. I did no web lookups: the CDC page date and the UNESCO capoeira "any gender" wording were left as stated.

## Fixed and re-checked
1. The climbing limit is now a low traverse, in four places:
   - Unit 20 Settings: "climbing only as a low traverse on the school's own wall or bar with its staff"
   - Unit 20 What students learn: "a low traverse where the school has a wall or bar and trained staff"
   - Unit 20 teacher notes: "Climbing only as a low traverse, with the school's trained staff and its equipment; no climbing above low traverse height."
   - Required access (line 122): "Climbing in unit 20 is only a low traverse on a wall or bar the school already has,"
2. Unit 20 What students learn now reads "paddling strokes on dry land only".
3. Unit 1 What students learn now reads "one throwing direction, equipment checked, water in warm weather, the buddy rule and what to do near water (S3.8.7)."

`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:physical-education-grades-6-to-8": {"docs/courses/physical-education-grades-6-to-8/frame.md": "80f71ea5f004f386"}} -->
