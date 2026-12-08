STATUS: PASS
Line: unit math-grade-1 03 (trusted final read)

I read docs/courses/math-grade-1/s03.md in full, cold. I checked it against the frame's unit 3 row and safety note, the scope and sequence unit 3 section (the day 57 mid-unit and day 68 end), the days.csv rows for days 40 to 70, and the five owned progression rows with their kindergarten assumes. The span, sections, kinds (16/6/5/2), the mid and end codes, the observation windows (53 to 54 and 66 to 67), the response (15 minutes on day 58, then days 69 to 70) and the 1,525-minute focus all match. I worked every key: T53, T67, P, P67, M1, M2, M3, C1, C2, S63, S64, S67, S67b, N65, all exits, the error register and the MP.8 constant-total-19 sums. All are correct, and no reserved evidence combination appears in an exit. Every day's minutes add up to 60. Two FIRMs were found:
- unitplan.py failed twice. Observe days 63 and 65 carry 1.OA.C.5 and 1.OA.A.1 in days.csv, but no field 5 item row named those codes.
- Field 8 allowed "small counters" and left out the frame's "keep pieces out of mouths" control. days.csv requires paper pieces larger than a small-parts tube.
Both are fixed. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/s03.md:69-70 | FIRM | data agreement (observe days) | Days 63 and 65 are observe days with 1.OA.C.5 and 1.OA.A.1 in days.csv, but field 5 had no item row for those codes. unitplan.py reported 2 failures. | Added a day 63 row (1.OA.C.5, contributing from S63 and S64, no new minutes) and a day 65 row (1.OA.A.1, contributing and descriptive from the day 65 exit, start unknown unscored). |
| docs/courses/math-grade-1/s03.md:153 | FIRM | safety | "cubes and small counters are used at the table under supervision" allows small pieces. It also leaves out the frame's "keep pieces out of mouths" and days.csv's rule that pieces be larger than a small-parts tube. | Replaced with: pieces larger than a small-parts tube with blunt edges, no food, cubes only at the table under adult supervision, kept on trays and out of mouths. |
| docs/courses/math-grade-1/s03.md:36 | SOFT | data field | The retrieval table omits days.csv retrieves on day 56 (mk-make-ten), day 57 (m1-equal-sign), day 61 (mk-make-ten) and day 65 (m1-add-take-problems). | Add four short rows. |
| docs/courses/math-grade-1/s03.md:18 | SOFT | alignment | MP.7 is named only on day 55. The scope names days 41, 55 and 68. | Add day 41 (swap addends) and day 68 (explanations). |
| docs/courses/math-grade-1/s03.md:125 | SOFT | exit kind | The goal map gives the day 65 exit kind as recognize ("points to"). The U3 exit asks children to produce two unknowns. | Change the kind to produce, or make the exit a pick. |
| docs/courses/math-grade-1/s03.md:235 | SOFT | exit | The day 67 exit has three asks (story, equation, mark a ten) against the "at most two parts" header. | Drop the ten mark (T67 already covers it). |
| docs/courses/math-grade-1/s03.md:163 | SOFT | wording | The plan names the reference curriculum by product name (Eureka Math, EngageNY). The frame also names it, so this is not a fault. | Say "the reference curriculum overview", as s02 does. |
| docs/courses/math-grade-1/s03.md:76 | SOFT | marking | The scale is two-level. DEFAULTS has three levels. | Use shown, shown with help, not yet seen. |

Counts: 2 FIRM, 6 SOFT.

For the layer above: days.csv safety for days 40 to 68 leaves out the frame unit 3 phrase "keep pieces out of mouths", which units 1 and 2 carry. Suggested: append "and out of mouths" after "Keep pieces on trays" in the day 40 to 68 safety cells. This is not blocking: the unit plan now states the control.
For the layers below: none found.

Checked:
- Header, sections, kinds and span; mid (day 57) and end (day 68) codes against days.csv, with all rows present
- Every retrieval key (days 40, 41, 45, 47), assessment key, exit key and error letter, worked by hand; reserved combinations checked against all exits
- Revision and product minutes against check_min (days 53 to 57 and 63 to 68); day 57 split 20 + 40; day 68 sums to 60; U6 and check_min sums for all 29 days
- Focus: 27 x 60 - 60 - 20 - 15 = 1,525, matching the scope
- Limits: within 20, three addends up to 20, properties unnamed, no number line or tape diagram; fluency without a timer, objects excluded from mental records
- Model sequence: ten-frame, then double frame, then towers and ten-sticks on day 47; withdrawals on days 58 and 64 match days.csv
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s03.md:69-70, added field 5 item rows for observe day 63 (1.OA.C.5) and day 65 (1.OA.A.1) as contributing evidence, with no new minutes.
2. s03.md:153, field 8 safety now matches the frame and days.csv (large pieces, no food, supervised cubes on trays and out of mouths).
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-1:3": {"docs/courses/math-grade-1/s03.md": "e734013e7759a21c"}} -->
