STATUS: FAIL
Line: unit physical-education-grades-6-to-8 3

I read s03.md in full with its generated facts (plan_facts.py). I judged it against the frame's unit 3 row and the lines that name unit 3 (the cross-subject math seam, retrieval of g4-pulse-body, carried models, health outcome 4), the scope's unit 3 section, the shorter path and the mid-year check, the days.csv rows for days 25 to 36 and the progression rows g6-heart-rate and g6-health-fitness-technique, with one hop to g4-pulse-body, g5-fitt, g7-effort-aerobic and g7-fitness-dance-outdoor-use. The day list matches days.csv, and so do the kinds (3, 3, 3, 2, 1). The retrieval-only field (days 25 and 26) matches the frame. The math seam holds: day 25 says "beats in a minute", and ratio words start on day 26. The conversions are right: 21 x 4 = 84, and 24 x 6 = 144. The stroke-volume explanation is right. Each day's minutes add to 45 (days 34, 35 and 36). Counts stay private and the number is never collected. I confirmed the MedlinePlus pulse source (one fetch): wrist placement, the neck cautions, and both 15 x 4 and 10 x 6. The read found one FIRM. The day 34 aerobic-endurance and flexibility items needed students to name the cues "stay tall" and "hold gently", which the plan never taught; the frame's cues are only "neutral spine, controlled speed, breathe". I fixed it by naming those two cues where day 27 models the jog and the stretch. The verdict as found was FAIL. After the fix it is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:10 (items at :46, :47) | FIRM | assessed before taught | Day 34's samples need "stay tall" (jog) and "hold gently" (stretch), but no day teaches these cue words. Students "name cues from memory" for cues never set. | Day 27 model line now reads: model upright jog posture with the cue "stay tall" and a gentle ten-second stretch with the cue "hold gently" (done) |
| s03.md:55 | SOFT | time | Day 34: one 40-second turn holds a squat, a push-up, a plank breath, a short jog lane, a 10-second hold and five cues: about 4 + 4 + 9 + 5 + 10 + 8 + 6 for moving between spots = 46 seconds. 5 x 46 = 230 of 240 seconds per group, so the "second look" has almost no time. It fits, with no slack. | Have students name each cue as they finish that move, and drop the second-look promise. |
| s03.md:57, 49-52 | SOFT | time | The day 35 half sheet holds two conversions, two explanations and a conduct answer in 5 minutes. This is tight for grade 6. | Read the case aloud, or give a frame for the explanations. |
| s03.md:14 | SOFT | layer above wording | "four parts" (muscular strength, muscular endurance, aerobic endurance, flexibility) differs from unit 2's three health-related parts (endurance, strength, flexibility). It is consistent with days.csv's four stations, but it could confuse. | Add "unit 2's endurance, split into aerobic and muscular". |
| s03.md:125 | SOFT | source link | The CDC heat link (/extreme-heat/...) differs from unit 1's (/heat-health/...). One may be a stale path. | Use one link in both units after a browser check. |
| s03.md:34 | SOFT | completeness | days.csv day 25 retrieval names the wrist or neck. The plan uses the wrist only and does not give the neck caution (one side, gentle, seated). | Add "neck only gently, one side, seated" or say the wrist only, on purpose. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: days.csv day 35 codes list SHAPE.S3.8.7 without `~`, though unit 3 only reviews it (day 33 marks ~SHAPE.S3.8.7, and the scope's rule says a review writes `~`). Suggest "SHAPE.S2.8.15; ~SHAPE.S3.8.7" on day 35, if the lead does not keep plain codes on check days on purpose (unit 2's day 23 does the same). The generated facts view then lists S3.8.7 as a unit 3 standard, "whole standard". That is a generator note, not a unit fault.
For the layers below: the day 34 turn timing goes to u03-1.

Checked:
- Day list, kinds, codes, retrieval days, check and respond days against days.csv, the frame and the scope.
- The skill arc: the teacher watches first tries on days 25 to 27, partner and self-checks on days 28 to 30, cards withdrawn on day 31, applied on days 30, 32 and 33, the check on days 34 and 35.
- Items: arithmetic, samples, error letters, the baseline squat cue repeated, conduct closed from days 33 and 35.
- Minutes on days 34, 35 and 36.
- Safety and sensitivity: privacy of counts, no maximum efforts, stopping for pain, water on days 27, 30 and 33, heat and lightning, medical guidance, no body measurements.
- Sources: MedlinePlus pulse verified (one fetch).
- APPROACH unit fields. unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s03.md field 2, day 27 modeling line: named the cues "stay tall" (jog) and "hold gently" (stretch) that day 34 asks for.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:3": {"docs/courses/physical-education-grades-6-to-8/s03.md": "cde37301161124b0"}} -->
