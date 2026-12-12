STATUS: PASS
Line: unit physical-education-grades-9-to-12 13

I read docs/courses/physical-education-grades-9-to-12/s13.md in full, with its plan_facts render. I judged it against the frame's unit 13 row and every frame line that names unit 13 (Seams, Models carried, Safety read, course-level checks), the scope's unit 13 section and course-level checks, days.csv days 161 to 174 (and days 84, 121, 122, 125, 190, 198, 199, 238, 242 and 282, which the plan cites), and the progression rows g11-chosen-activity-skills, g11-tactics-in-chosen and g11-safe-conduct, one hop along assumes and hands_on. The unit plan agrees with the layers above:
- Day span, kinds (U3 F2 A6 C2 R1), codes, assessed days and the day list all match. The day list is word for word (the gate checks it).
- Retrieval sits on day 162 on the four grade 10 rows days.csv names. The late-elective readiness check sits in day 161's last ten minutes, as days.csv marks it.
- The two-day check splits into three groups of five watched for five minutes each, with the others writing. Every item in the 45-minute and 35-minute clocks adds up, and at least half of each lesson is moving.
- The cue card is withdrawn after day 169, before the check. The first tries are watched by the teacher on day 161. The short-path and fold-in days match the scope.
- The safety, heat, wet-weather, room-with-nothing, injury and body-talk controls are present.
- All ten items are teacher-judged, each with look-fors and a meet and a miss sample.

I found no FIRM. The verdict as found is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:3 | SOFT | wording | "the course meets about 2 a week" while the frame sets 2.5 on average (school day = 2 x course day) | "about 2 or 3 a week" |
| s13.md:175 | SOFT | exit | Day 170's exit tests turn-sharing (error F, S3.12.2). It does not test the day's goal of tactics adjusted under a new condition | Add a tactic change to the case, e.g. "Your new partner signals for more time and the patch moves. Adjust and say why." |
| s13.md:68 | SOFT | item kind | Item 8 is coded S2.12.4 (create or join dance forms) but asks for an explanation; the doing is in item 4. days.csv calls S2.12.4 the dance's "tactic code", so this is allowed | Name in field 2 that S2.12.4's joining is shown in item 4 and explained in item 8 |
| s13.md:10 | SOFT | APPROACH field | The frame's grade 11 outcome per standard (S1, S2, S3) is not stated as a line each. The pairs imply it | One line per standard from the frame's grade 11 outcomes |
| s13.md:32 | SOFT | wording | The label "Start-of-year check:" is meant for unit 1. Here it holds the late-elective readiness check | "Readiness check (grade 11 elective taken in grade 12):" |
| s13.md:45-57 | SOFT | usability | The clock and observation prose is very compressed (for example "use two, five and two"). A teacher with no prep time must decode it | Name each block in words where the minutes are given |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: none. There is no u13 section file, and unitplan.py names no lines for unit 13's layer below.

Checked:
- The header's days, school days, weeks and kind counts, against days.csv.
- Codes and pairs per chosen activity, against days.csv's marking notes and the frame's owner units.
- Field 4: retrieval rows and day 162, the late-elective readiness on day 161 (10 minutes = 4 x 2 + 2), and the rule 6 repair on day 162.
- Field 5: item per code; one ask; new case (the second watched episode, changed targets on day 173); taught before assessed; look-fors and samples; timing (2+4+5+11+15+3+2+3 = 45; 5 students x 60 s = 5 min per group; 23 brisk minutes).
- Conduct recorded on 168 and 170 with a private written cue and a retry on 171. The 64-session fallback is on 169.
- Course-level checks 198/199 and 238/239. The handoffs to 175, 190, 242 and 282.
- Error register, field 7 marking and respond minutes, field 8 safety, low-equipment, wet-weather and room-with-nothing versions, the family note in English and Spanish, and sources.
- APPROACH unit fields: standards in our own words, cues, settings, baseline cue repeated, movement words and sentence frame, injury role.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s13.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-9-to-12:13": {"docs/courses/physical-education-grades-9-to-12/s13.md": "3eb26cecd2cddbea"}} -->
