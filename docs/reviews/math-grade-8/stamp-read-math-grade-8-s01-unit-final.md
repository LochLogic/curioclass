STATUS: PASS
Line: unit math-grade-8 01 (trusted final read)

Read docs/courses/math-grade-8/s01.md in full against the frame (unit 1 row, seams, models, checks), the scope and sequence (unit 1 section, earlier-row register, fold-ins), days.csv days 1 to 20, and the progression rows m8-rigid-motions, m8-congruence and m8-angle-facts. Day span, sections, kinds (9, 3, 6, 1, 1), codes, readiness on day 1, rebuilding on days 2, 3, 4 and 6, the day 7 coordinate record, the mid-unit check on day 11 with responses on days 12 and 13, the day 19 check and day 20 respond all match. Every coordinate image, distance, area and timing total checks out. One FIRM as found: the P1 threshold and short Meets sample for the exterior angle stopped at "180 minus C" and never reached the frame's claim that the exterior angle equals the two remote interior angles. Fixed; PASS after the fix.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-8/s01.md:98, 109 | FIRM | wrong content (key) | The P1 threshold and short Meets sample accept the exterior angle as "180 minus C" without showing it equals A + B. The key and the frame (unit 1: exterior angle equals the sum of the two remote interior angles) require that. | Threshold now reads "the exterior angle as 180 minus C, hence A + B"; the short Meets ends "180 minus C, which the angle sum makes equal to A + B." (done) |
| docs/courses/math-grade-8/s01.md:114 | SOFT | exit | The day 6 exit is billed as "one question" but asks two things: (a) reflect and explain signs and quadrants, (b) side and area. | Split it, or keep (a) as the exit and move (b) into guided practice. |
| docs/courses/math-grade-8/s01.md:114 | SOFT | evidence | The days.csv notes for days 6 and 7 say "teach and assess ... a coordinate polygon area". The scored day 7 record has no area part, and area appears only in day 6's formative exit. | Add one area clause to the day 7 record, or name day 6's exit as that area evidence. |
| docs/courses/math-grade-8/s01.md:15 | SOFT | wording | "Why do triangle angles form a straight angle (day 17)?" belongs to day 16's goal. Day 17 is the exterior angle. | Change "(day 17)" to "(day 16)", or ask the exterior-angle question for day 17. |
| docs/courses/math-grade-8/s01.md:194 | SOFT | sensitivity list | Reads lists the game board and pattern settings but leaves out the readiness garden plan, so the list of contexts its problems show is incomplete. | Add "garden plan" to the settings listed. |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none
For the layers below: the day 18 and day 19 section plans should carry the corrected P1 threshold (exterior angle = A + B). unitplan.py reported no unit 1 section-file lines.

Checked:
- Header, sections, kinds, day list and codes against days.csv; focus 760 of 800 minutes recomputed.
- Readiness items 1 to 4 and keys; retrieval keys (3-4-5, 140 degrees, 2-3-6 not closing, 115 degrees, (3,-2), (-6,-4)).
- M1 to M3, S1 to S4, P1 and P2 keys recomputed (all images, lines, angles, the half-turn about (3,2), the rotate-then-translate sequence, the area-12 rectangles); day 6 exit and day 7 record keys.
- Timing: day 1 readiness 10, day 11 check 10, day 18 50, day 19 5 + 35 + 10, day 20 50.
- Error letters defined and used consistently; practices MP5 day 8 and MP3 day 14 match the scope.
- Supplies and safety match days.csv; scissors controls present; paper path; no calculator.
- Credit lines map days 2 to 18 to IM lessons 1 to 17; lesson 16 adjustment on day 17.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md, P1 threshold (line 98) and P1 short Meets sample (line 109): the exterior angle is now concluded equal to A + B.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-8:1": {"docs/courses/math-grade-8/s01.md": "bd7132f68ec89e21"}} -->
