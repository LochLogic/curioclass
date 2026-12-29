STATUS: FAIL  
Line: section math-grade-6 6.1

I read `u06-1.md` in full, all seven non-day pieces, the complete unit plan, the relevant course rules and data rows, and the four receiving day pages. The mathematical sequence, assessment coverage and error routes are coherent. One timing fault in the section's common scanning instructions needs correction before the final read. The daily exit questions themselves are sound.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-1.md:63,80` | FIRM | timing | Day 96 reserves five minutes for three grade 5 retrievals. Line 63 requires scanning every answer before revealing the result, at three seconds per large mark or five per written response. The only combined-scan exception is the earlier grouping question. The decimal sum and fractional product require 30 × 3 × 2 = 180 seconds. Reading the grouped expression requires another 30 × 5 = 150 seconds. That is 330 seconds of teacher scanning in 300 seconds, before recording attempts or repairing any miss. The short path retains this entire block. | Add a specific combined scan for these three retrievals. Give 60 seconds to record all three in one large, aligned row, 180 seconds to scan the 30 rows at six seconds each while students check their work, and 60 seconds to demonstrate the relevant corrections. State this exception in line 63 and `opener.md:12`, and carry the split into `d096.md:42`. Keep all three retrievals and their unmarked status. |
| `u06-1.md:14` | SOFT | content | “Dividing by zero cannot be reversed” leaves the status of division by zero unclear. The following sentence correctly identifies the loss of uniqueness in a zero product. | Replace the sentence with “Division by zero is undefined. Multiplication by zero cannot be reversed to recover a unique input.” |
| `u06-1.md:44` | SOFT | other | “More than ten of thirty” is correct for the named class, but `UNIT-PLAN.md:114` specifies more than a third everywhere. The opener and day pages already use the proportional wording. | Replace “More than ten of thirty means many” with “More than a third of the class means many.” |

Counts: 1 FIRM, 2 SOFT.

**Data fixes for the lead:** none. The timing correction fits the existing ten-minute Teach block and preserves the three retrieval items.

**For the layer above:** `s06.md:265` specifies 5 + 10 + 20 + 10 + 5 = 50 minutes at home. `DEFAULTS.md:8` and `LESSON-DAY.md:257–260` require 30 to 40 minutes on these teaching days. Replace the unit's home timing sentence with “At home, use 30 to 40 minutes for selected practice, explanation to the adult and the independent five-minute exit. Follow the day's At home block.” Preserve the separate assessment and revision instructions. The section's four home paths already meet the course default.

**For the layers below:** Carry the day 96 retrieval timing correction into `d096.md:42`. The remaining day-level observations are listed in the days report.

**Checked / not checked:**

- Checked the section against `s06.md:11–27,41,53–55,71–73,93–96,116–120,136,192–197,224–231`, all four `days.csv` rows, and the applicable parts, items, wrongs, errors, handbacks, materials, ledger, hard-to-see, source and source-map rows.
- Checked `contrasts.md`, `family.md`, `hanger.md`, `opener.md`, `record.md`, `rows.md` and `tapes.md`. The hanger has equal arms, the unknown and three unit weights on the left, and eleven unit weights on the right. The practice tapes represent the intended quantities.
- Checked the six owned assessment items. M1 and S1 build on day 97's substitution and strict comparisons. M2 and S2 build on days 96–97's quantity definitions and allowed inputs, with expression writing continuing in section 6.2. M3 and S3 build on days 96, 98 and 99's equations, matching operations and checks. Their reserved numerical cases remain distinct.
- Verified the cited preparation narratives and adaptation topics against [Tape Diagrams and Equations](https://im.kendallhunt.com/MS/teachers/1/6/1/preparation.html), [Truth and Equations](https://im.kendallhunt.com/MS/teachers/1/6/2/preparation.html), [Staying in Balance](https://im.kendallhunt.com/MS/teachers/1/6/3/preparation.html) and [Practice Solving Equations and Representing Situations with Equations](https://im.kendallhunt.com/MS/teachers/1/6/4/preparation.html). The preparation pages identify the CC BY 4.0 license.
- The predicted errors are explicitly marked from memory in the plan and register. Classroom timing remains untested. No finding relies on an earlier review.
- Both requested `dayshape.py` reports passed with zero engine mismatches. The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check math-grade-6` passed with zero failures. Direct read-only lesson checks returned no failures for any of the seven pieces.
- Printed layout and physical classroom delivery were not verified.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:math-grade-6:6.1": {"courses/math-grade-6/u06-1/contrasts.md": "31354e6c917b3bc3", "courses/math-grade-6/u06-1/family.md": "26b1908951227e27", "courses/math-grade-6/u06-1/hanger.md": "4be4531a46321f1f", "courses/math-grade-6/u06-1/opener.md": "a0f62ab2b0f75b81", "courses/math-grade-6/u06-1/record.md": "6675c43dcdf64cbd", "courses/math-grade-6/u06-1/rows.md": "3ca305f079cf6ccf", "courses/math-grade-6/u06-1/tapes.md": "748e86318f96b08d", "docs/courses/math-grade-6/u06-1.md": "3c31c0f3e1638c9a"}} -->
