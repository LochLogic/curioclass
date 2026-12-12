STATUS: FAIL
Line: unit physical-education-grades-9-to-12 7

I read docs/courses/physical-education-grades-9-to-12/s07.md in full, along with its plan_facts output. I judged it against the frame's unit 7 row, Seams, Readiness, Safety read and Required access lines; the scope's unit 7 section, course-level checks and shorter-path tables; days.csv days 81 to 91; the progression rows g10-stretch-technique, g10-skill-fitness-training, g8-fitness-dance-apply, g7-skill-fitness-use and the grade 9 rows they assume; the grades 6 to 8 days that R1 and R2 cite (231 and 123); and the PE approach, lens, defaults and SHAPE lines for S1.12.7, S1.12.8 and S3.12.2. Everything matches the layers above: the day list, kinds, codes, the readiness on day 81 after the hook (the frame treats units 1 and 7 the same way), the day 82 retrieval, the check on days 89 and 90, the respond day 91 with unit 8's readiness, the short paths, the six-stretch and landing content, the safety controls and the $15 cost. As found, the read had one FIRM. On check day item 2, the teacher has 20 seconds to watch five students run the ladder, cone curve and reaction signal at the same time, side by side. One teacher cannot mark one accurate step per box for five ladders at once, and the growth comparison with day 84 depends on that mark. The fix was made and the unit now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:59 | FIRM | cannot run in its minutes | The check gives 20 s for the ladder, cones and reaction with "five abreast" in separate lanes. One teacher cannot mark two box pairs a student for five ladders at once, plus give each student a near or far signal. The landings in the same block are already staggered, at one student every 4 s. | Added: "For the ladder release one student every four seconds down the row, watch that student's two box pairs, then point their near or far mark." That is 5 x 4 s = 20 s, the same staggering as the landings. |
| s07.md:144 | SOFT | weak exit | The day 81 exit asks for the calf hold the day has just practiced, so it is not much of a new case. | Ask for the finishing hold for a stretch picture not modeled that day, or for a different activity's finish. |
| s07.md:31 | SOFT | two asks | R1 asks students to plan a dance pattern and a fitness station and also show both, all in 40 s a group. | Give the pattern and the station, and ask only for the joined performance on tempo. |
| s07.md:120 | SOFT | thin practice | One tiny hop and one short bound per student per session gives only about four landings from flight before the check (days 85 to 88). | If the safety read allows, allow two or three low hops early in the session on mats. |
| s07.md:21 | SOFT | wording | "Keep its private activity log through day 80" is unclear: it does not say whose log or what to do with it. | Reword it as unit 6's private log being carried into grade 10. |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none. (plan_facts reports that g8-fitness-dance-apply was last used in grade 9, day 61, which by the count rule would make it retrieval. The frame's Seams table and days.csv set it as readiness on day 81, and the scope lists that as settled, so the unit plan follows them correctly.)
For the layers below: no section plan for unit 7 exists yet. Day pages for 89 and 90 should carry the staggered ladder release.

Checked:
- The day list matches days.csv word for word (unitplan.py). The header kinds (4 understanding, 3 fluency, 1 application, 2 check, 1 respond), the codes per day, and the assess days 81 (readiness), 89 and 90 (end) and 91 (readiness) all match.
- Readiness R1 and R2 cite the right earlier days (grades 6 to 8, day 231 in unit 18 and day 123 in unit 10). The 4 + 5 + 1 = 10 minutes fit. The repair on day 82 runs in the warm-up plus the first 5 focus minutes. The day 82 retrieval is 4 x 1 minute.
- The skill arc: new moves are first tried with the teacher watching (81, 84, 85). Stations come on 86 and the group-led routine on 87. Cue cards are withdrawn on 88, before the check. Baselines are on 81 (holds) and 84 (ladder feet), and the check repeats the same cues.
- Minutes: days 82 to 88 are 2+5+6+21+7+2+2 = 45, days 81 and 91 are 35 + 10, and check days are 1+5+5+4.5+18+10.5+1 = 45. Watches are 3 x 90 s and 3 x 210 s, with 6 x (30 + 5) s = 210 s for the holds. Conduct item 4 is 6 x 1 min on day 87, and day 88 is named for the 64-session path. Moderate activity is 23 minutes or more.
- Items: each of the four items has look-fors, a meets sample and misses with error letters. 3a and 3b use different new cases on the two days. Nothing is scored from a day a skill is first taught. Fitness results are never scored.
- Facts: the six stretch positions, "dynamic before, static after, hold thirty, no bounce", hop versus bound, the skill-related parts, and the 225 weekly minutes (SHAPE guidelines) are all correct. Sources are named.
- Safety and sensitivity: mats or dry grass only for landings, standing-only work on a hard floor, no partner stretching, heat, water, injury and nurse guidance, private records, no gender split, no body talk, the counselor, and the safety read before use.
- The approach fields are present (unit fields 2, 5, 7, 8, 9, 10), with a low-equipment version and a wet-weather version.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s07.md field 5, check-day first block: the ladder release is now staggered at one student every four seconds, with a per-student signal.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-9-to-12:7": {"docs/courses/physical-education-grades-9-to-12/s07.md": "86a012631bff60be"}} -->
