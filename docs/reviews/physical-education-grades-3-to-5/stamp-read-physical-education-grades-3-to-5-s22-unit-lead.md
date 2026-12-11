STATUS: PASS
Line: unit physical-education-grades-3-to-5 22

This was the lead read after three failed contributor reads. I read the full Routines unit plan (s22.md) and its facts view from plan_facts.py. I judged it against the unit 22 frame row and every frame line that names the unit (assessment, readiness and retrieval, required access, devices, models carried, year-end carry), the scope's unit 22 section, shorter-path tables and course-level checks, the eight days.csv rows, and the progression rows for g5-gym-dance-sequence, its five `assumes` rows, g4-dance-ideas, g3-kind-groups and g6-dance-sequences. I also read the PE APPROACH, STANDARD activity-time rule and lens, and the seven named SHAPE codes. First I checked the earlier contributor FIRMs. Every unit-plan FIRM they listed has been fixed in s22.md. The ones still open are faults in the generated facts view (model carried, g3-rope last use, supplies, S1 codes in notes). Under this brief those are generator notes, not FIRMs against the unit. As found, the plan had one FIRM. Check item 2 accepted a description in place of the idea's name, but the day 221 goal and g4-dance-ideas both say "names the movement idea". It is fixed. No FIRM remains.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s22.md:38 | FIRM | Check item kind vs goal verb | Item 2's look-fors accepted "a name, description or gesture that distinguishes the shapes". The Meets sample ("Your arms went from corners to curves") never names the idea. The day 221 goal says "names the movement idea changed" and g4-dance-ideas says "names the idea used". | Look for the idea named as shape, by word or sign. Meets: "The shape changed. Your arms went from corners to curves." A description that does not name the idea is marked partly. Fixed. |
| s22.md:100 | SOFT | Day 217 exit | The prompt says "describe the change", but the goal is to name the idea. The Meets sample only implies the name "pathway". | Prompt: "Name the idea you changed as you show a link you haven't tried today." |
| s22.md:101 | SOFT | Day 218 exit | Only the held end is sampled, but "hold the start and end" is the day's feedback. | Ask for the last phrase between a held start and a held finish. |
| s22.md:102 | SOFT | Day 219 exit | A clean repaired link shows the result but not the comparison. | Show the earlier join and then the repaired join. |
| s22.md:28 | SOFT | Placement | The leave-out fallback for units 13 or 14 sits in the dance retrieval row. | Move it to its own line under the table. |
| s22.md:66 | SOFT | Check workload | The teacher marks eight parts for two movers in two lanes at the same time. This is possible but heavy. | Offset the two lanes' starts by about 10 seconds. |
| s22.md:60 | SOFT | Error source | Rows C and E say "anticipated from memory" with no source to check. | Add "source to check" or the progression note it comes from. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none. (Generator note, not a layer above: the plan_facts.py / unit_skeleton.py view still says the frame names no carried model for unit 22, although frame.md:268 lists cue-words. It gives g3-rope's last use as grade 3 day 72 with "readiness", although days.csv retrieves it on day 149 and scope line 74 says retrieval. It lists no supplies, although every day note names mats, ropes and a music track or drum. It says days.csv does not cite the S1 codes, although every note from day 215 to 221 names them.)
For the layers below: none.

Checked:
- The day list matches days.csv word for word on all eight rows: day, school day, kind, goal, codes and note. The section is 22.1, the end check is day 221 and the respond day is 222. Header school days 430 to 444 and weeks 22 to 25 agree with the scope.
- Retrieval: g3-rope, three g4 motor rows and g4-dance-sequence on day 215, and g4-dance-ideas on day 217, as the days.csv retrieves column and scope lines 74 and 393 place them. The plan has no readiness check, and the frame says none is needed.
- Shorter paths: the 64-session drops of 218 and 219 fold into 220. The 10-days-short fold of 218 into 220 keeps 10 minutes. The 25-minute period keeps the rotation and the knowledge task. All match the scope tables.
- Skill arc: model on 215, then a link tried alone under the teacher's eye. First full try as the baseline on 216, contrasts on 217, partner symbol reading on 218. Cards withdrawn on 219, before the check on 221. Respond on 222 is a six-part routine built back up to eight, with a unison extension.
- Items: three items with one ask each, look-fors and two samples. Item 2 holds tempo, height and path and changes only shape, so it cannot be answered by elimination. Conduct matches frame row 304.
- Time: day 221 is 3+3+4+22+2+1 = 35. The check is 6 visits x (3 x 60 s + 30 s) = 21 of 22 minutes. The 25-minute period is 1+1+2+17+1+2+1 = 25, with 15 paired 60-second turns = 15 of 17. MVPA is at least 18 of 35 minutes, which meets STANDARD's half-lesson rule.
- Safety: mats inspected and secured, no inverted balances, separate mat and rope stations, rope-arc clearance, mat use under supervision only. No-mat standing substitutes are recorded as adaptations. Wet day, water break and shade, nurse guidance and a rest role are covered. The safety source is marked "source to check".
- APPROACH fields: standards in our own words, cues, setting, outcome and how it is checked, check, marking and response, space and wet day, family note in English and Spanish.
- unitplan.py check: PASS on s22.md before and after the edit. No u22 lines.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s22.md field 5, item 2: the look-fors and Meets sample now require the movement idea (shape) to be named, with a description alone marked partly.
unitplan.py check: 0 failures on s22.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:22": {"docs/courses/physical-education-grades-3-to-5/s22.md": "2b6336f7a84ad80c"}} -->
