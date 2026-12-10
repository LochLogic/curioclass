STATUS: PASS
Line: unit physical-education-grades-k-to-2 15

Lead read of unit 15, Circuit sequences (days 161 to 170), read in full through plan_facts.py against the frame row and the lines that name the unit (models carried, cross-subject, mid-year check), the scope section, shorter path and leave-out bridges, all 10 days.csv rows, the g2-travel-jump-balance and g2-stretch-why rows with their assumes and hands_on, the seven named SHAPE codes, the PE approach, lens, STANDARD and UNIT-PLAN fields. I opened both earlier contributor reports first. Every FIRM they fixed in s15.md still stands fixed: the one-way lane on the day 168 exit, the 20-minute schedule, the two private ten-second pulse counts, the day 161 baseline on the met, partly or not yet scale, and the stretch reasons taught on day 164. As found, the authored unit plan has no FIRM. The two faults that failed the earlier reads are in generated lines, not in s15.md. Field 2 renders the six reused `~` codes as "begun here; owned later", and field 8 renders "none named" for tools and supplies even though every note names cones, tape lines and mats. The s15.md prose already names each code's earlier owner (line 14) and the equipment and soft-surface rule (lines 91 to 93). Both faults are listed for the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s15.md:47 | SOFT | Transfer | The day 169 prompt (after a playground game) is close to the day 165 exit (after tag). | Use a distinct case, such as stretching after a warm-up walk before a hike. |
| s15.md:46 | SOFT | Scoring | The examples cover a full hold and an immediate step, but not one steady count and then a step. | Mark that as partly, at baseline and at the check. |
| s15.md:85 | SOFT | Response grouping | Group E (weight shift) has no check mark to group from, because the shift is not on day 169. | Group E from the day 162 and 167 exit watches. |

Counts: 0 FIRM, 3 SOFT.

For the layer above:
1. frame.md:27, replace "A row's `~` codes are begun in that unit and named in What students learn with their owner." with "A `~` code on a day is begun there or used again in a new setting after its owner (scope-and-sequence.md line 18); What students learn names its owner." scripts/unit_skeleton.py (about line 1770) then labels a `~` code with an earlier owner "used in a new setting; owned in unit N", so unit 15 renders S1.2.1 (unit 8), S1.2.2 (unit 1), S1.2.3 (unit 9), S1.2.5 (unit 2), S2.2.6 (unit 6) and S3.2.3 (unit 1) as reused, not begun.
2. scripts/unit_skeleton.py TOOLWORDS (line 458) does not match "Equipment:", cones, tape or mats, so field 8 renders "none named" for unit 15. Add "equipment|cones?|mats?|tape" so the render lists days 161 to 170, and keep the frame's Required access soft-surface rule in view.
3. frame.md Models carried, cue-words row: "Units 2 to 22, every later unit (model_in of every motor row); goes on to grade 3", so cue-words (model_in of g2-travel-jump-balance) renders in field 2 with effort-scale and pulse-check.
For the layers below: none.

Checked:
- Day list: all 10 rows match days.csv word for word. Section 15.1 covers 161 to 170. Kinds are 3/4/1/1/1. Band school days 322 to 340, grade 2 days 2 to 20, weeks 1 to 4.
- Retrieval on 161, 162 and 164 matches the retrieves column. The pulse-check matches the frame model (ten seconds after rest and after running). Leave-out bridges for units 12 and 6 match the scope. Short path 163 to 165 and 167 to 168, with 167 dropped first. Mid-year 201 and 202 with respond 203, then grade 3 hands_on.
- Skill arc: teacher-watched first sequence (161) and shift (162), speed and direction changes, the partner card (166), the cue strip away on 168 and a new route on 169. Stretching only after the warm-up, no bouncing.
- Items: one performance observed on three cues plus one private knowledge ask, with look-fors, meeting and missing samples, and a baseline comparison. One conduct mark from mat practice, per the day 169 note. Eight teaching-day exits.
- Time: 2+5+18+3+1+1 = 30, with 6 x 3 = 18 and five 30-second turns plus 30 seconds to rotate. 20-minute version: 2+2+12+2+1+1 = 20, with 6 x 2 = 12. Respond day 30.
- Safety: one-way lanes, separate return path, one child per mat, soft-surface rule for hands-down work, standing finishes on hard floors, low jumps, no rolls or assisted stretches, water and shade, wet-day room, private pulse and effort, medical guidance. Safety source marked "source to check".
- APPROACH fields and the family note in English and Spanish. The course has no DEFAULTS.md, and the plan makes no claim that it does.
- unitplan.py check: PASS s15.md, and no u15 section lines.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s15.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:15": {"docs/courses/physical-education-grades-k-to-2/s15.md": "84b5b2cadc7d5641"}} -->
