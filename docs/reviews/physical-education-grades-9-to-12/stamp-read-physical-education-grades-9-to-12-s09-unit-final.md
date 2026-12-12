STATUS: FAIL
Line: unit physical-education-grades-9-to-12 9

I read docs/courses/physical-education-grades-9-to-12/s09.md in full, with its plan_facts output. I judged it against the frame's unit 9 row and every frame line that names unit 9 (seams, swaps, the grade 10 mid-year check, cross-subject, For the lead 3), the scope's unit 9 section and course-level checks, days.csv days 105 to 120, the progression rows g10-games-culture and g10-challenges-leadership with one hop each way (g8-culture-matters, g9-encourage-feedback, g11-lead-feedback), the four SHAPE ids, PE APPROACH, UNIT-PLAN, DEFAULTS and the lens. The day list matches days.csv word for word. Kinds, codes, readiness (day 106), retrieval (day 108), the draft, feedback and revision days (112, 114), the two-day check, the respond day and the seams to days 118, 119, 158, 159, 188 and 281 all agree with the layers above. The 1863 laws, the catch rules and Sheffield's 1877 adoption were checked against the National Football Museum page the plan cites. The arc runs from solo tries with the teacher watching (107), to pairs, to led rallies. The cue card goes on day 113, before the check. The check days add to 45, and the watch and writing slots fit (3 groups x 5 min = 15; 4 rows x 90 s + 2 = 8). As found, the read had one FIRM: the supplies line said to use tape "instead of rope", but the safety paragraph, the frame's cost cell and days.csv all name a rope as the low net. I fixed it. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s09.md:113 | FIRM | contradicts itself and the layer above (equipment and safety) | "Use existing lines or flat tape instead of rope" drops the rope net that the frame ("a rope as a net"), days.csv ("a rope as a low net (a tape line on the no-equipment path)") and the plan's own line 115 ("the low visible rope, secured to padded supports") all keep | Replaced with "Allow $20 provisionally for light balls and a rope. Hang the rope as a low net on padded supports, or use existing lines or flat tape where no rope can be set up safely." (done) |
| s09.md:163, 176 | SOFT | tight time | Day 107 leaves 3 minutes for the hook, the 1896 and 1900 Olympic contrast, the rule card and the kick-volley demonstration. The five repair minutes are spent even when the repair is only for a small group | Let the 5 focus minutes go back to the hook when a third or fewer missed |
| s09.md:19 | SOFT | wording | "The cases supply context for grade 6 social studies" reads backwards. The frame says the social studies lean was taught years before, so the cases carry their own context | "Grade 6 social studies (ss6-complex-societies) came years before, so the cases carry their own short context." |
| s09.md:147 | SOFT | exit | Day 110's exit has two asks (try two changes, then say why) | Split into a try and a one-line reason, or keep as one "why" ask |
| s09.md:148 | SOFT | exit coverage | Day 111's exit samples only the football case, not the country-dance case taught that day | Add the dance case on another day's closure, or accept it (2b is drafted on day 112) |
| s09.md:150 | SOFT | exit | Day 113's exit has two asks (lead a restart, then show and name the cues) | Keep the cue recall only, since it is the day the card goes |
| s09.md:113 | SOFT | fact to check | "beach balls from Unit 3": the frame gives unit 3 a light volleyball trainer ball, not beach balls | "light trainer balls from Unit 3" |
| s09.md:181 | SOFT | new skill watched | On day 112 the first game-leadership turns run in six groups at once, so the teacher cannot watch each first try | Watch a first game turn per group on day 112 before the practice record starts on day 113 |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none
For the layers below: none from unitplan.py (no u09 lines printed). Section 9.1, when written, should carry the rope or tape net choice as field 8 now gives it.

Checked:
- The day list compared with days.csv by script: 11 rows, no differences. The header's kind counts (U4, F2, A2, C2, R1) match.
- Codes per day, skills, assessed days (115, 116 end), readiness on day 106 (frame and days.csv), retrieval on day 108 (the retrieves column) and the reteach on day 107 (warm-up plus the first five focus minutes; a third of the class as the threshold).
- Seams: the mid-year check on days 118 and 119 (S2.12.14, S3.12.5, S3.12.8, records carried unscored), S3.12.7 at year-end on days 158 and 159, Unit 15 on day 188, Unit 22 on day 281, SEL g10-rel-lead-follow with PE first.
- The arc: solo tries with the teacher watching on 107, pairs, then led rallies. The card goes on 113, and the baseline cue is repeated at the check.
- The items: each has look-fors, a meets sample and a miss sample with its letter. Each is assessed after it was taught. The case is drafted on 112, given feedback, revised on 114 and scored on 115.
- Time: teaching days, check days (2+3+6+11+15+3+3+2=45), the respond day (45) and the practice-record arithmetic.
- Safety and sensitivity: no headers, no contact, no jumping, no human targets. The wet-weather, hard-floor and bare-room versions are given. Water breaks, heat rules and first aid are named. There is no sacred or ceremonial game, the family-game swap needs its source, and the sensitivity confirm is kept. No weighing, ranking or public picks. The 18-plus line is in the family note.
- The APPROACH fields: standards in own words, cues, settings, the check, marking by the teacher, space and supplies, the family note in English and Spanish, sources, movement words with a sentence frame, the injury role.
- One fact checked on the web: the National Football Museum page (Cambridge allowed catching; Sheffield gave a free kick for a fair catch; Sheffield adopted the FA laws in 1877).
- unitplan.py check: PASS on s09.md.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s09.md field 8 supplies line: the rope as a low net on padded supports is kept, and tape or existing lines are now the fallback, matching the frame, days.csv and the plan's own safety paragraph.
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-9-to-12:9": {"docs/courses/physical-education-grades-9-to-12/s09.md": "c3e627740731623f"}} -->
