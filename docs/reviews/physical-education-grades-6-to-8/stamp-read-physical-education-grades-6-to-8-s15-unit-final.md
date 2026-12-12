STATUS: FAIL
Line: unit physical-education-grades-6-to-8 15

Read docs/courses/physical-education-grades-6-to-8/s15.md in full with its plan_facts output, against the frame's unit 15 row and every frame line naming unit 15 (check rule, held retest, seams, cross-subject, mid-year and year-end rows, the lead's item 2), the scope's unit 15 section, How the band runs, Shorter path and course-level checks, the days.csv rows for days 193 to 202, 239 and 240 (and 192, 231, 241, 242, 287 where the plan names them), the progression rows g8-fitness-test-track, g8-tech-judge and g8-goals-obstacles with one hop (g7 assumes, g9 and g10-tech hands_on), and the SHAPE lines for S2.8.10, S2.8.19, S4.8.6, S4.8.7 and S3.8.7. The day list, kinds, codes, retrieval days, held check and respond day, cue ("baseline, goal, plan, retest"; baseline cue "steady pace"), safety and sensitivity controls, cost and short paths all agree with the layers above. As found, the read failed on two FIRMs: day 194's focus held work with no minutes left in the day, and the end-of-unit technology item reused day 201's taught case. Both are fixed in the unit plan; the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s15.md:170 | FIRM | time | Day 194 runs 4 equipment + 8 instant + 5 warm-up + 21 rotation + 3 cool-down + 4 closure = 45 (field 5), yet its U6 focus also asks students to set a fitness goal, select matching practice and watch a model of adjusting practice. Those have 0 minutes; the 4-minute closure holds the exit. | Focus cell now "Field 5. Enter the first result privately in the rotation's 30 recording seconds. The goal and its practice are set on 196." (Adjusting a level trend is already modeled on day 200.) |
| s15.md:172 | FIRM (part of the 170 fault, not counted again) | time | Goal setting needs a home once it leaves 194. | Day 196 focus now "Set a fitness goal from the baseline, then frequency, intensity, time and type." |
| s15.md:177 | FIRM | check item reuse | End-of-unit item 4 (line 61: a paid sensor that skips slow walking) repeats day 201's taught case (a paid counter missing slow steps), so the remembered day 201 answer gives two of the three ratings (UNIT-PLAN rule 4; the plan's own "Use fresh cases"). | Day 201's first case is now "a paid local counter that misses marching in place" (same error F, new case); item 4 unchanged. |
| s15.md:60 | SOFT | item | Item 3 bundles four asks (update the plot, trace four steps, show a change and why, include a fix for stalled progress) and shares 90 seconds with item 1; a student whose line rose meets a hypothetical stall. | Drop "Include a fix for stalled progress" or ask it only when the line leveled. |
| s15.md:147 | SOFT | exit | Day 200 exit's Meets and Miss describe presses only; loop and reach users take the same exit. | Add one Meets per test (even steps; smooth reach and return). |
| s15.md:108 | SOFT | clarity | Respond day: unclear whether every student rotates through all four six-minute rounds or only through the rounds of their own marks. | Say "each group works the round of its lowest cue, then the next". |
| s15.md:196 | SOFT | supports | APPROACH C11 asks each unit to name its movement words; U9 gives a sentence frame and demonstrations but no word list (the row's words: baseline, test, progress, goal, record, retest, accuracy, privacy, obstacle, access). | List the words in U9. |
| s15.md:112 | SOFT | cost | Five boxes with rulers against the frame's $5 for "a ruler"; the paper-strip option covers it, but the line reads as one ruler. | "Borrow rulers or use marked paper strips; $5 at most." |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: Section 15.1 has no separate section file in this merged unit plan; day pages for 194 and 196 should follow the moved goal setting (194: baseline only; 196: goal, then FITT), and day 201's first tool card is the counter that misses marching in place.

Checked:
- Header days, school days, weeks and days by kind against days.csv and the scope (322 to 335 and 390 to 392 are grade 8 school days 2 to 15 and 70 to 72).
- Day list word for word (unitplan.py), codes per day, ~SHAPE.S3.8.7 conduct on 239 only, the held check (frame's exception) and respond day 240.
- Retrieval-only field 4 against days.csv retrieves (194, 195, 197) and the frame's retrieval rule; no readiness check is placed or needed.
- Skill arc: tried with the teacher watching on 193, practice alone (196, 198, 200), changed conditions (198), personal circuit (199); cue cards withdrawn before day 200's exit, before the 239 check.
- Every end-of-unit item: one part per row, kind matches the verb, look-fors and two samples, error letters match the register; only taught content assessed; process marked, never the result.
- Time: ordinary day 4+6+5+24+3+3 = 45 and 4+4+4+18+2+3 = 35; days 194 and 239 = 45 and 35; rotation 6 x 3.5 = 21 (30 s entry + 2 min test + 30 s record + 30 s change); knowledge 90+90+120 = 300 s; marking 30 x 90 s = 45 min; respond 4 x 6 = 24 focus; 202 6 x 4 = 24; MVPA at least half.
- Safety and sensitivity: no testing to exhaustion, no bounce, padded knees on hard floors, heat and water breaks, indoor wet-weather move, low-equipment version, private results never posted or graded, no body measures, gender-neutral private groups, injury roles, disclosure steps, safety and sensitivity reads named with the frame's sources.
- Short paths match the scope (64: 196, 198, 199, 201 dropped; 10-days-short: 198 into 200).
- APPROACH fields: standards in own words, cues, settings, grade outcomes and checks, skill, knowledge and conduct tasks, teacher-watched marking, space and wet-weather, family note in English and Spanish, sources and "from memory" marks.
- Facts: back-saver sit-and-reach and modified push-up form, heat guidance, SEL goal steps card word for word, math 6.EE.C.9 lean, health units 8, 17, 26, 27, g10-tech handoff.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s15.md:170, day 194 focus cut to the baseline entry in the rotation's recording time.
2. s15.md:172, day 196 focus now sets the fitness goal from the baseline before FITT.
3. s15.md:177, day 201's first tool case changed to a counter that misses marching in place, so item 4 is a new case.
unitplan.py check: 0 failures on s15.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:15": {"docs/courses/physical-education-grades-6-to-8/s15.md": "fe6940bf1d874260"}} -->
