STATUS: PASS
Line: unit math-grade-7 03 (trusted final read)

Read docs/courses/math-grade-7/s03.md in full, cold, against the frame (unit 3 row, seams, models, scissors control), the scope and sequence (unit 3, the compass-day rule, check 1, focus), days.csv rows 34 to 44 (with 45 to 46 for the following check), progression row m7-circles and its assumes, plus the shared context. The circle mathematics is correct throughout: formulas, exact and 3.14 estimates, the sector argument, and the area-not-proportional contrast. The 120-minute major-work allocation matches the scope. As found, the read failed on four FIRMs:
- Assessment items were made and revised inside teaching days 37, 38, 41 and 42, cutting day 41's area lesson to 14 minutes and leaving day 43 unscored.
- E4 scored 7.RP.A.2a, b and d in a day 43 window that lists only 7.G.B.4.
- Day 35 lacked the compass controls in days.csv's safety field.
- Day 40's scissors control said only "use precut sectors if needed", which disagreed with field 8.
All four are fixed in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:59, 171-176 | FIRM | contradicts days.csv; a part that cannot run | E1 to E3 took 26 of day 41's 45 core minutes, leaving 14 for days.csv's goal (areas of whole and partial circles). E4 took 12 minutes of day 37. Revisions took 4 minutes of day 38 and 12 of day 42. Day 43's 40 minutes were unscored. | E1 to E3 are made in day 43's 40 minutes (8 + 14 + 18, with E3 the one extended task) and scored after class. Days 37, 38, 41 and 42 are restored to teaching, and the Focus line no longer subtracts assessment minutes (done). |
| s03.md:58 (old) | FIRM | contradicts days.csv | E4 scored 7.RP.A.2a, 2b and 2d in the day 43 end window (codes 7.G.B.4 only). | Removed E4 and its look-fors. The plan states that unit 2 assessed 7.RP.A.2 and that days 34, 36 and 39 practice it (done). |
| s03.md:169, 106 | FIRM | safety | days.csv day 35 requires inspecting compasses, demonstrating how to set the point, covering the point before carrying and counting compasses back into a closed tray. The plan had only "teacher demonstrates a compass" and "keep compass points on paper". | Added all four controls to the day 35 row and to field 8 (done). |
| s03.md:174, 106 | FIRM | safety; self-contradiction | Day 40 said "Use precut sectors if needed" with no supervision or closed-scissor pass. Field 8 said precut sectors "replace cutting". | Day 40 now reads: precut sectors or supervised cutting, scissors passed closed, students rearrange the sectors in either case. Field 8 matches (done). |
| s03.md:55-57 | SOFT | owner | All items were owned by section 3.1, but area is taught in 3.2 and applications in 3.3. | Owners set to 3.2, 3.3 and 3.2. These lines were already being edited (done). |
| s03.md:26 | SOFT | wording | "Section 3.1 carries every listed standard" is true but reads as if 3.1 were the whole unit. | Write "Section 3.1 introduces every listed code". |
| s03.md:102 | SOFT | response groups | "H and I test representations" now comes only from the exits on days 34 and 36. | Optional removal. |
| s03.md:142 | SOFT | exit | The day 39 key adds the stray sentence "This is not a claim that any curved graph is proportional." | Delete it. |
| s03.md:117 | SOFT | source | The Maryland Science Safety Manual page numbers (50 and 121) were not verified. | Source to check. |
| s03.md:32 | SOFT | returns | The unit 7 return days (133 and 134) are not confirmed against the scope (day 132 for polygon area). | Recheck when unit 7 is read. |

Counts: 4 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: no section or day files exist yet. When they are written, day 43 is a fresh scored sitting of E1 to E3, and day 35's compass and day 40's scissors controls must appear on those days.

Checked:
- Days 34 to 44, sections 3.1 to 3.3, kinds (5 U, 4 A, check, respond) and codes against days.csv.
- Retrieval on days 34 (m6-equivalent-ratios) and 38 (m6-polygon-area).
- MP5 on day 36 and MP8 on days 36 and 40.
- Major minutes: 30 on days 34, 36 and 39, and 5 on each of the other six teaching days, for 120 of 450.
- Minutes add to 50 on every day.
- All arithmetic: E1 to E3, exits 34 to 44 (including 9.1 and 36.3 as circle areas for radii 1.7 and 3.4, and 245.31), the error register and retrieval keys.
- Pi exact versus 3.14 and 22/7.
- Calculators after estimates; household lids and string; no body or food contexts.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. s03.md field 5, U6 days 37, 38, 41, 42 and 43, U3 day 43, U7, the closing claim and Focus: the assessment moved to a fresh day 43 sitting, and the teaching cores were restored.
2. s03.md field 5: E4 (7.RP.A.2 codes) removed from the day 43 window.
3. s03.md U6 day 35 and field 8: the four compass controls from days.csv added.
4. s03.md U6 day 40 and field 8: the scissors and sector control aligned with days.csv and the frame.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-grade-7:3": {"docs/courses/math-grade-7/s03.md": "546f1481dbfb5536"}} -->
