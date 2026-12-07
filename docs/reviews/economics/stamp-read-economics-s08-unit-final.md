STATUS: PASS
Line: unit economics 08 (trusted final read)

Read cold: docs/courses/economics/s08.md in full, against the frame's unit 8 row, informed action and personal finance rules, the unit 8 teacher background, the scope and sequence's unit 8 section, days.csv days 59 to 67, the progression rows econ-earning-income (with ss8-public-budget one hop back), econ-spending-consumer and econ-insurance-identity, the lens, the standard's check-set part and DEFAULTS.md. Days, sections, kinds, codes, the retrieval task on day 59, the informed action on days 62 and 63 (look back on day 80), the tax return on day 64 opening identity protection, and the assessment and respond days all match the layers above. Every computed key checks out: budget remainders 230 and 435; pay 840 to 630; payment totals 275, 303 and 432; insurance 144/644, 216/316 and 180/380; the practice return gives taxable income 9,900, tax 993 and a refund of 257. The advertising study's citation and design are right. One FIRM was found: the plan contradicted itself on how the assessment is scored ("secure, partial or missing" by component in field 5, but "scored 0 or 1" and groups "from the 0 cells" in field 7). Fixed. Verdict as found: FAIL; after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/economics/s08.md:129,131 | FIRM | self-contradiction | Field 5 records each component as secure, partial or missing. Field 7 scores items 0 or 1 and builds the day 67 groups from "0 cells". | Line 129 now reads "teacher-judged by component after class, each recorded secure, partial or missing". Line 131 now builds the groups "from the partial and missing cells". |
| docs/courses/economics/s08.md:123 | SOFT | minutes | The repair goes in "the next day's warm-up", but days 61 and 65 have no warm-up minutes (12+20+13+5 and 10+15+10+10+5). | Name the part that gives up five minutes on those days, or move the repair to the following day. |
| docs/courses/economics/s08.md:154 | SOFT | check set | Tennessee is "not yet compared", although the frame asks for it and days.csv day 64 cites Tennessee's personal finance course. | Do the Tennessee comparison. |
| docs/courses/economics/s08.md:50,52 | SOFT | one ask | Item 3 asks four questions. Item 5 joins the T1.6 roles to a three-sentence closing claim. | Split the closing claim into its own prompt. |
| docs/courses/economics/s08.md:99 | SOFT | goal map | The day 62 exit kind is "recognize", but the exit asks for a stated action and a source limit (produce). | Change it to "produce". |
| docs/courses/economics/s08.md:22 | SOFT | attribution | Says "Keep unit 7's claim-evidence-reasoning". The model comes from unit 2 (frame models table). | Write "claim-evidence-reasoning, from unit 2". |
| docs/courses/economics/s08.md:147 | SOFT | wording | Stray space in "$16,100 ." | Delete the space. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: the section plan must give minute allocations for days 59, 60, 62, 63 and 64 (only 61, 65, 66 and 67 are set here). It must recheck the tax row 9,900 to 9,950 against the published 2026 table, and check the federal consumer finance agency's status before days 61 and 62, as the frame's background asks. No u08 section plan was present to compare.

Checked:
- Agreement with the frame, the scope and days.csv: days, sections, kinds, codes, assessed days, the day 59 retrieval task and its targeted support, the informed action and its look back, the tax-return day and the renting extension.
- The arc: the compelling question, supporting questions per day, a closing claim on day 65 revised on day 67, and the action as the student's choice.
- Every key recomputed. The Blake, Nosko and Tadelis citation (Econometrica 83(1), 2015) and its design, the Lewis and Reiley figures, and the trade commission's 44 percent figure for social-media fraud.
- Minutes on days 61, 65, 66 (45 + 5) and 67.
- Safety: made-up brands and quotes, no family questions, scams shown as patterns only, insurance and disability notes, sensitivity study named.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s08.md field 7 (lines 129 and 131): the day 66 scoring and the day 67 grouping now use secure, partial or missing, as field 5 does.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:economics:8": {"docs/courses/economics/s08.md": "0852519809d01188"}} -->
