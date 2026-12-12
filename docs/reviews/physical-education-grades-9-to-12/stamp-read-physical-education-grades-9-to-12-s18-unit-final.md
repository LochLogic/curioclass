STATUS: FAIL
Line: unit physical-education-grades-9-to-12 18

Read docs/courses/physical-education-grades-9-to-12/s18.md in full with its data facts (plan_facts.py), against the frame's unit 18 row and every frame line naming unit 18 (seams, carried models, readiness and retrieval, assessment, shorter path, sensitive ground, counselor units), the scope's unit 18 section, course-level checks and shorter-path tables, days.csv days 227 to 241 (and 254 to 256 for the handoffs), the progression rows g11-health-interests, g10-choose-active-apply, g11-plan-for-self and g12-goals-interests, the PE APPROACH, lens, UNIT-PLAN fields, DEFAULTS and the SHAPE lines S4.12.3, S4.12.4 and S3.12.3. Most of the plan agrees with the layers above: days 228 to 237, one section, kinds (understanding 2, fluency 1, application 5, check 1, respond 1), codes per day, the day 229 retrieval on both rows, the one check day with six groups of five, conduct (encourages a partner, S3.12.3 review) marked once from day 233's record, the 237 respond day, the 64-session drop of 232, and the handoffs to 238 to 240, 254 to 256. The card is used through 232 and withdrawn on 233, before the check; first tries on 228 are watched. As found, it had two hard faults: field 4 said retrieval only with no word on the frame's rule that a grade 11 elective taken in grade 12 meets its grade 10 rows as readiness checks (s17 applies that rule; s18 did not), and field 8 kept every station to walking and marching and stored the bands, balls, mats and discs, against days.csv's sampling stations of closet gear. With only one kind of station, day 229's "notes on the health part" each station builds could not differ. Both are fixed in s18.md. Minutes add up: teaching day 2+3+4+30+2+2+2 = 45 with six 4-minute watches plus 6 minutes = 30 on 228; check day six 5-minute watches (5 x 50 s + 50 s) = 30 in focus, with one writing rotation for the two reasons and 25 moving minutes; short check day 2+3+27+2+1 = 35 with 4.5-minute rotations (5 x 45 s + 45 s); short teaching day 4+4+4+15+2+3+3 = 35.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s18.md:24-35 | FIRM | readiness, layers above | Field 4 said retrieval only. The frame (Readiness and retrieval) makes a grade 11 elective's grade 10 retrieval a readiness check for a student taking it in grade 12, given in the last ten minutes of the previous unit's respond day. The 229 task retrieves g10-choose-active-apply, so for that student it is a readiness check on day 227. s17 applies this rule, but s18 was silent on it. | Added after the retrieval table: the same prompt as a readiness check in the last ten minutes of day 227 for that student; a miss takes 228's warm-up and first five focus minutes (rule 6), keeping the hook and baseline. |
| s18.md:99 (and 12, 119) | FIRM | content, layers above | "Leave mats, bands, balls and discs stored" with walking and marching at every station contradicted days.csv's sampling stations of closet gear (mats, bands, balls, discs, a walking loop). It also left day 229's notes on "the health part" each station builds with one answer (endurance) everywhere. | Field 8: a band-row station (strength, bands checked for wear) and a standing-stretch station after the warm-up (flexibility) were added beside the loop, so stations differ in their health part; mats and discs stay stored. Field 2 line 12 now places the walking and tap options at the loop and spot stations. Field 10 now says the safety read checks band work, with light bands only and no mat work. |
| s18.md:45 | SOFT | item | Item 2's meeting sample (brisk marching trains endurance) and item 4's (made-up tap code) sit close to the day 228 think-aloud (endurance, making up rhythms). The students' answers are their own, but the samples echo the model. | Use a band-row or stretch sample for item 2. |
| s18.md:144-158 | SOFT | field U6 | The days table has no kind, no "who holds what is carried" and no tool column (UNIT-PLAN section field 6); "All days use no tool" covers the tool part only. | Add the kind and holder to each row. |
| s18.md:155 | SOFT | time | On day 233 the six 5-minute conduct watches fill all 30 focus minutes, leaving the switch and water minutes to run inside the watches. This works only if the teacher gives no whole-class instruction in focus. | Say that the switches run without stopping the class, or use six 4-minute watches. |
| s18.md:119 | SOFT | source | The page numbers 49, 51 and 104 for the federal guidelines were not checked here. | Mark the page numbers "source to check" until the sensitivity read confirms them. |
| s18.md:133 | SOFT | exit | E234's miss "Both are healthy" is filed under C (good for everyone means it fits me). It reads more as a missing interest link than C's idea. | Acceptable, or give a miss that names a general benefit as the personal reason. |

Counts: 2 FIRM, 5 SOFT.

For the layer above:
- days.csv day 227 (unit 17's respond day): add to its note "A grade 11 elective taken in grade 12 meets g10-choose-active-apply two grades back: for that student the day 229 retrieval's grade 10 part is a readiness check in the last ten minutes of this day." (The same gap sits on day 216 for unit 17; the scope's Leave-out bridges line names only day 161 for this case and could name 216 and 227 too.)

For the layers below: none (section plans, days and items not opened; unitplan.py names no u18 file).

Checked:
- Header, day span, section, kinds and the day list against days.csv (generated list, gate PASS).
- Codes per day, owned skill, carried models (goal-cycle, calm-steps), S3.12.3 owner (grade 9 unit 2) against frame and progression.
- Retrieval on 229 and the grade 12 elective readiness rule.
- End-of-unit assessment against the frame's Ends (skill: the matched activity's main cue; knowledge: a written reason for each choice; conduct: encourages a partner); every part of S4.12.3 and S4.12.4 has an item; look-fors and meeting and missing samples on each; nothing scored from a first-teaching day (support modeled on 231, marked from 233).
- Exits on 228 to 235: one ask each, new cases, kinds match the goal map; error letters one misconception each.
- Minutes on teaching, check, respond and short-period days (arithmetic above).
- Shorter path against the scope (232 only).
- APPROACH fields and sensitive ground: own-words ids, cues, settings, teacher marking with no hands up, low-equipment and room-with-nothing versions, wet weather, heat, injury and medical roles, no body talk, counselor and disclosure steps, changing policy, family note in English and Spanish, 18 and over.
- US spelling, no em dashes, no product names.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s18.md field 4 (line 35): added the grade 12 elective readiness check in the last ten minutes of day 227, with its reteach on 228.
2. s18.md field 8 (line 99), field 2 (line 12), field 10 (line 119): band-row and standing-stretch stations added so stations differ in their health part, in line with days.csv's sampling stations; mats and discs stay stored; the safety read now covers band work.
unitplan.py check: 0 failures on s18.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-9-to-12:18": {"docs/courses/physical-education-grades-9-to-12/s18.md": "6a5385a3f2922a8d"}} -->
