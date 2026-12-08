STATUS: PASS
Line: unit math-grade-5 03 (trusted final read)

Read docs/courses/math-grade-5/s03.md in full against the frame (unit 3 row, seams, models, source map), the scope and sequence (unit 3 section, focus table), days.csv days 22 to 41, the progression rows m5-fraction-times-whole and m5-fraction-area (with m4-fraction-times-whole and m4-area-perimeter-formulas as their assumes), DEFAULTS.md and the CCSS text of 5.NF.B.4a, 5.NF.B.4b and 5.OA.A.1. Days, sections, kinds, goals, codes, retrieval days 22, 25 and 31, the day 29 brace return, the day 39 saved records, the day 40 check, the day 41 response and the materials all agree. Every product, tiling count and error answer was recomputed and is correct. As found, one FIRM: the plan called the day 40 fresh prompts T1 and T2 "unscored practice". days.csv day 40 names them as the check's fresh prompts and its MP8 and MP7 evidence, and they are the only evidence for the a x q ÷ b form of 4a and for products shown as rectangular areas in 4b. The plan also contradicted itself ("T1 and T2 check these explanations"). This is fixed, and the read passes after the fix.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-5/s03.md:19, 57-58, 74 | FIRM | layer agreement, coverage | T1 and T2 were "unscored practice", against days.csv day 40 (fresh short prompts, MP8 and MP7 evidence) and the plan's own line 23. That left parts of 4a and 4b unassessed. | Made them fresh, scored prompts in the closing claim, the item rows and the scoring line (done). |
| docs/courses/math-grade-5/s03.md:56-58 | SOFT | layout | A blank line split the assessment table, so the T1 and T2 rows lost their header. | Blank line removed (done, in the edited lines). |
| docs/courses/math-grade-5/s03.md:24 | SOFT | internal wording | "Day 38 practices taught methods ... without new content" against "Teach every part of 5.NF.B.4a through days 22 to 38" and day 38's generalize goal. | "Day 38 consolidates taught products and states the general rule from them, without time pressure." |
| docs/courses/math-grade-5/s03.md:103 | SOFT | extension | The garden extension runs inside S3's ten saved-evidence minutes. The scope and days.csv place it as a replacement for a parallel application. | Run it in the fourteen synthesis minutes after S3, for students done early. |
| docs/courses/math-grade-5/s03.md:21-22 | SOFT | field | There is no "parts by verb" line for 5.NF.B.4a and 4b (units 1 and 2 have one). | Add one bullet for each code, with teach, practice and check days. |
| docs/courses/math-grade-5/s03.md:51 | SOFT | leftover | "Note (days.csv): in the day list, day 40; read it before writing the items." is template text. | Delete the line. |
| docs/courses/math-grade-5/s03.md:37-39 | SOFT | layout | The "Earlier rows this unit assumes" lead-in has no table after it. | Add the table or drop the lead-in. |
| docs/courses/math-grade-5/s03.md:61 | SOFT | wording | "Work is made on an earlier day than its score" no longer held once T1 and T2 are scored the same day. | "Saved work is made ..." (done, beside the FIRM fix). |

Counts: 1 FIRM, 7 SOFT.

For the layer above: day 38's kind in days.csv is Fluency while its goal is "Generalize fraction multiplication from repeated partitioning". Suggest kind Understanding (the rigor split becomes 960 understanding, 0 fluency, 120 application). This is not needed for this pass.
For the layers below: section 3.5 should treat T1 and T2 as scored day 40 prompts; it should also place the garden extension outside S3's minutes.

Checked:
- Days 22 to 41, sections 3.1 to 3.5 and their days, kinds (15 understanding, 1 fluency, 2 application, 1 check, 1 respond), goals and codes against days.csv; retrieval on 22, 25 and 31 matches the scope; the brace return on day 29 takes five minutes and is never nested.
- Math: S1 15/7, S2 12/35 (distractors 12/7 and 12/12), S3 35 tiles of 1/36 = 35/36, extension 7/3 x 5/12 = 35/36 with 140 tiles of 1/144 each way; T1 36/7; T2 6/98 = 3/49 = 12/196 (distractor 6/21); exits 11/6, 5/9, 20/9, 3/5 (15 tiles), 6/7 (42 tiles), 27/7, 57/8, 30/7, 28/9, 90/7, 1/21, 1/36, 1/54 (6 tiles of 1/324), 3/28, 5/24, 15/32 (30 tiles of 1/64), 7/27, 16/81, 6/49; variants 39/4 (45/4), 44/5 (41/5), 35/33 > 15/33.
- Minutes: day 39 is 60 and 45 (S1 to S3 take 28); day 40 is 4+10+18+23+5 = 60 and 45 with eight minutes of checking; day 41 is 60 and 45; rigor 900/60/120 of 1,080; 1,045/1,080 = 96.8 percent (a lower bound consistent with the scope's allocation).
- Mixed numbers are rewritten as single fractions, with no unlike-denominator sums; scaling is not assessed; materials are strips, grids and rulers on paper with no cutting and no calculator; MP8 and MP7 are placed.
- unitplan.py check: PASS on s03.md before and after the fix.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s03.md line 19 (closing claim), lines 57 and 58 (T1 and T2 rows now "fresh, scored", the blank line that split the table removed) and line 74 (the scoring line) now treat T1 and T2 as scored day 40 evidence. Line 61 now reads "Saved work is made ...".
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-5:3": {"docs/courses/math-grade-5/s03.md": "8c6592b529f1ba6c"}} -->
