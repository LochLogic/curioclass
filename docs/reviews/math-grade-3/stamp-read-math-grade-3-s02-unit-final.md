STATUS: PASS
Line: unit math-grade-3 02 (trusted final read)

Read docs/courses/math-grade-3/s02.md in full, cold. I checked it against the frame (unit 2 row, seams, area-model row), the scope and sequence (unit 2 section, day 60 check), days.csv days 23 to 38, the m3-area-concepts and m3-area-multiply progression rows, DEFAULTS.md, the lens and the rubric summary. Span, sections, kinds (6/3/5/1/1), codes, assessed day 37, respond day 38, retrieval days 23, 27, 28, 31 and 36, practices (MP7 day 26, MP6 day 28) and the focus arithmetic (810 of 840, 96.4 percent) agree. All keys are correct:
- 9 squares; 8, 21, 6, 3 and 7 square units.
- 15 grid intersection points for 2 by 4.
- 48, 63 and 40.
- The L-shape is 7 × 4 + 3 × 2 = 3 × 6 + 4 × 4 = 34, with the 46 double-count and the 28 omission errors.
I web-checked the cited California Department of Education physical-hazards page; it exists and names sharp objects and trips. One FIRM as found: day 36 could not hold the planned in-class written feedback. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-3/s02.md:62, 72, 111 | FIRM | cannot run in its minutes | Day 36 planned written feedback "during practice" at 1 minute per child (30 children = 30 minutes) plus an 8-minute revision before class ends. The day is 60 minutes: 5 fact warm-up + 5 retrieval + 15 saved task + 8 revision leaves 27. Those 27 minutes must also hold the missing-length teaching and the exit, so 30 minutes of feedback cannot fit. | Feedback is written after day 36 class. The revision takes the first eight minutes of day 37, which used the sitting's eight spare minutes (8 + 42 + 5 + 5 = 60). Item 6, Sitting and Marking were edited to match. |
| docs/courses/math-grade-3/s02.md:22 | SOFT | wording | "Days 25, 30 and 33 practice established methods without new content", but day 30 first fades tiles to ungridded rectangles. | "Days 25, 30 and 33 are fluency days built on established methods". |
| docs/courses/math-grade-3/s02.md:85 | SOFT | exit kind | Day 29's exit "Pick the best square unit" is kind recognize, but the goal asks students to explain what coverage tells. | Add "and say why"; kind produce. |
| docs/courses/math-grade-3/s02.md:57-62 | SOFT | format | The "Part (own words)" column quotes the standard's text verbatim. | Paraphrase each part in own words. |
| docs/courses/math-grade-3/s02.md:100 | SOFT | source | Error C cites "Geometric measurement Progression, PDF page 4". That early page treats gaps and overlaps for length, not double-counted area. | Add "source to check" or cite the area pages (PDF 15 to 17). |
| docs/courses/math-grade-3/s02.md:37 | SOFT | empty generated table | The "Earlier rows this unit assumes" lead-in has no table under it. | Regenerate the skel table for unit 2 only, or drop the lead-in. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below: the day 36 and day 37 section plan (u02-3.md), if it schedules feedback and revision inside day 36, should move the revision to day 37's first eight minutes. (Not opened; check on its read.)

Checked:
- days.csv agreement (script compare of the generated day list: matches).
- Balance and focus minutes.
- Retrieval answers: 10, 12, 1 cm, 6 cm and 7 cm.
- Every item key and wrong answer, the L-shape boundary lengths, and the sitting and day 38 minutes.
- Units: square cm, m, in, ft and improvised.
- No 3.MD.C.7c before unit 4.
- The California Department of Education source exists.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s02.md Item 6 (line 62): feedback after day 36 class, revision in day 37's first eight minutes, then scored.
2. Sitting (line 72): revision 8 + fresh items 42 + directions 5 + marking 5 = 60. Day 36 feedback is now written after class, about one minute per child.
3. Marking (line 111): one minute per child after day 36 class.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-3:2": {"docs/courses/math-grade-3/s02.md": "4a1d0c339eba0a12"}} -->
