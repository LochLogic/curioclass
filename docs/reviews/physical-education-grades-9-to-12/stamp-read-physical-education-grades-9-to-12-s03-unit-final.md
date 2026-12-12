STATUS: PASS
Line: unit physical-education-grades-9-to-12 03

I read docs/courses/physical-education-grades-9-to-12/s03.md in full, with its data facts from plan_facts.py. I judged it against the frame (unit 3 row, Seams, Models carried, Safety read, Paper path, the grade 9 mid-year row), the scope's unit 3 section, course-level checks and shorter path, days.csv days 24 to 40, and the progression rows g9-lifetime-sport-skills, g9-force-motion and g6-analyze-skill, with one hop to the grade 8 play rows and the grade 10 rows that receive the handoff. The layers above agree with the plan on all of these: the day span, kinds (4/3/3/2/1), codes per day, check days 35 and 36 with the swap, the conduct sample on day 35 only, the readiness check on day 24, the retrieval on day 26, the course-level carry on days 38 and 39, the 64-session drops (27, 31, 32, 33, with day 34 absorbing 32) and the fold days (27, 31, 33). Every block of minutes adds up: teaching days 45 and 35, check days 45 and 35, the five-minute group turn (150 + 30 + 75 + 45 = 300 seconds), baselines of 7.5 minutes, respond day 45 and 35, and marking time. There are enough moderate-to-vigorous minutes (at least 23 of 45 and 18 of 35). The volleyball and golf cues and the lever and torque facts are right and sourced. Swing safety follows the progression row and the frame. The cue card is withdrawn midway through day 34, before the check. Every teacher-judged item has look-fors and two samples. Verdict as found: no FIRM; PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:65 | SOFT | new case | The lever inset in item 3 ("which point travels faster at the same turning rate") repeats the day 30 sketch and the U7 day 30 planned question, so that sub-part tests recall rather than a new case. The same inset on both days also lets it leak between the two check days. | Use a new object on each day for the inset (for example, a swinging door handle near the hinge versus at the edge on day 35, and a rotating sprinkler arm on day 36). |
| s03.md:49 | SOFT | time | The 30-second turn holds a pass, a spoken observation with a force reason, a changed pass, a comparison, a set and a serve. That is about 20 to 25 seconds with no fumbles, which is tight. The plan's reserve (the end of the footwork block) covers it. | Optionally give 35 seconds per student and take the 25 seconds from the 45-second club changeover. |
| s03.md:153 | SOFT | one ask | The day 33 exit asks for two things: mark a line and show its finish. | Keep "mark your own clear target line" as the exit and move the finish to the closure watch. |
| s03.md:31 | SOFT | one ask | The readiness item asks for both the phase and the cue. | Ask only "Give the cue that fixes it"; the phase is shown by the cue. |
| s03.md:186 | SOFT | waiting | The day 33 field course runs five lanes for 30 students, so about six wait per lane. The plan covers them with footwork, but there are few swings each. | Run half the class on the rally courts while the other half plays the course, then swap (balls grounded between). |
| s03.md:126 | SOFT | field 9 | Field 9 holds the full note in both languages, where UNIT-PLAN.md asks for a one- or two-sentence summary (the note itself is family.md). | Move the note to family.md when it is written. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none
For the layers below: the section plan and days should take field 4's day 25 repair order (repair, then hook) and the day 26 retrieval minutes (3 + 1); unitplan.py printed no lines for u03 files.

Checked:
- Day list against days.csv (gate) and kinds/codes/assess per day by hand; header counts.
- Readiness (g6-analyze-skill on day 24, last ten) and retrieval (three grade 8 rows on day 26) against the frame's Seams and days.csv; rule 6 reteach timing.
- End-of-unit assessment: items, owners, codes, new layouts each day, look-fors and samples, conduct from the record, growth against the baseline.
- Arithmetic of every day shape, the check rotation, marking and respond day, and the short paths against the scope's tables.
- Facts: volleyball and golf cues, force/torque/tip-speed physics, MS-PS2-2 lean; sources named.
- Safety: swing space, one swinger per lane, one direction, foam balls and plastic clubs, recording only on a school device and deleted, heat, wet and bare-room versions, injury roles.
- APPROACH.md unit fields (standards in own words, cues, settings, outcomes and how checked, baseline, marking, space, family note, sources, EL words and frame, extension, two rooms, disclosure steps and counselor).
- Standards codes S1.12.1, S2.12.13, S3.12.2, S2.8.18 in shape-pe-2024.txt.
- unitplan.py check: PASS on s03.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-9-to-12:3": {"docs/courses/physical-education-grades-9-to-12/s03.md": "667421a4e526e268"}} -->
