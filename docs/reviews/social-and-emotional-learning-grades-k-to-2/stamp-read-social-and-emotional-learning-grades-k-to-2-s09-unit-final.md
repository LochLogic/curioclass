STATUS: FAIL
Line: unit social-and-emotional-learning-grades-k-to-2 9

I read s09.md in full, cold, along with its plan_facts render. I judged it against the frame row for unit 9 and every frame line that names it (leave-out bridges, cards carried, health and social studies seams, the grade 1 year-end check), the scope's unit 9 section with its course-level checks and shorter path, days.csv days 83 to 93 (and the later days the plan cites), the seven g1 progression rows with their K assumes rows, the CASEL lines for the seven codes, SEL STANDARD sections 5 and 7, APPROACH, the lens and UNIT-PLAN.md. The day list matches days.csv word for word. The sections, kinds, codes, retrievals, observe and end days, safety voicing and disclosure steps all match the layers above. As found, the read failed on three FIRMs. First, items 1 and 2 on day 91 had no minutes in which every child could be marked. Second, item 9 reused the snack case that days.csv names for the day 89 model. Third, item 3's rotation reused the stamp case from the day 86 exit. All three are fixed in the unit plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s09.md:67 (and 71, 72, 89, 124) | FIRM | cannot run in its minutes | Items 1 (RS7) and 2 (RS6) are listed as observed items on day 91. The only time for them is 4 minutes of puzzle roles and 2 of paired refusal for 30 children: 240 s / 30 = 8 s a child for both roles, and 120 s / 30 = 4 s a child. The 9 observation minutes and field 7's 12 marking minutes all go to item 3. The short path has the same problem (2 minutes for refusal and a puzzle turn). | Added to line 67: "On either path, mark items 1 and 2 only for the children seen during the puzzle and refusal minutes; every other child's leading and refusal marks come from items 10 and 9 on the page." |
| s09.md:84 | FIRM | item not a new case (rule 4) | Item 9's pressure line is about "taking someone else's snack", the case days.csv and the frame set for the day 89 model, so a child can give a remembered answer. | Changed it to "a figure's line about taking another child's stickers from their cubby." |
| s09.md:75 | FIRM | item not a new case (rule 4) | Item 3's day 92 rotation offers "one stamp for two pictures", but the day 86 exit (line 98) is "sharing the only stamp". | Changed it to "one hole punch for two cards". Updated the sensitivity list at line 150 to match (hole punch, sticker). |
| s09.md:79 | SOFT | elimination | Item 4 sizes three cases with each size used once, so a child can get the third size by elimination. | Two cases of one size, or a fourth case. |
| s09.md:55 | SOFT | case overlap | The retrieval repair "retry with a fallen square" is close to item 4's small case (a paper square falls). | Use another dropped object in the repair. |
| s09.md:63 | SOFT | card words | The leave-out bridge says "pause before picking a safe next move", but days.csv day 83 says to teach "stop, think, choose" in one-step form. The card's words are not named. | Name "stop, think, choose" as the one-step cue. |
| s09.md:109-120 | SOFT | sources | Error sources read "Anticipated from item N", not "from memory" (APPROACH field 6, rule 16). | Add "from memory". |
| s09.md:47 | SOFT | comes back day | "unit 17 to starting a class fix on day 177": days.csv models g2-sm-step-forward (retrieving g1-sm-step-forward) on day 175. Day 177 is its Application. | Say day 175. |
| s09.md:130 | SOFT | cross-reference | "the field 10 pictures": the picture records are in fields 2 and 5. | Say fields 2 and 5. |
| s09.md:136 | SOFT | family note | "This week" is used for a six-week unit. The meter words differ from the card ("small, I can fix it" against "small: fix it myself"). The I-statement and refusal words are not given. | Use the card words and add the frames. |
| s09.md:67, 73 | SOFT | tight time | Item 3 at 45 s a pair is about 22 s a child for size, three parts, the wait and the end. Feasible but tight. | Note a short-path or overflow turn. |

Counts: 3 FIRM, 8 SOFT.

For the layer above: none
For the layers below: Section 9.3's day pages should treat items 1 and 2 as marked only where seen, with items 9 and 10 as each child's RS6 and RS7 marks. Section 9.3's item 9 case is now stickers, not the snack. Section 9.2/9.3's item 3 rotation uses a hole punch, not a stamp. Section files not opened.

Checked:
- Header, sections, kinds and week and school-day arithmetic against days.csv and scope
- Day list word for word against days.csv (script compare, all 11 rows)
- Codes and skills per day, observe day 91, end day 92, respond day 93
- Field 4 retrievals and opening placement against the days.csv `retrieves` cells and notes; the leave-out bridge for K unit 6
- Seams: health G1 unit 7, health K unit 3, social studies ss1-community-problems; comes-back days 100, 116, 153, 156, 161, 175/177, 182
- Skill arc: shown, coached and withdrawn days for meter, I-statement and refusal/puzzle cues
- Every item: one ask, new case, kind, look-fors and two samples; owner sections; rule 4 reuse against exits and retrieval cases
- Time: days 91, 92 and 93, the short path and the marking minutes (arithmetic shown in the table)
- Safety: teacher voicing, calm scripted partner lines, disclosure steps, tidy without chemicals, no personal content scored
- APPROACH fields 2 to 10, the family note in English and Spanish, the leave-out ids, the logic model pointer, places used
- unitplan.py check

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s09.md line 67: added the sentence that marks items 1 and 2 only where seen, with items 10 and 9 giving every child's mark (both paths).
2. s09.md line 84: changed item 9's case from the snack to another child's stickers from their cubby.
3. s09.md line 75: changed the item 3 rotation from "one stamp for two pictures" to "one hole punch for two cards". Updated the line 150 sensitivity list to match.
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:9": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s09.md": "701a40c0919e91ac"}} -->
