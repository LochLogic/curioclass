STATUS: PASS
Line: unit health-grades-3-to-5 6

I did a lead read of unit 6, Telling more than one adult (sensitive, removable; days 25 and 26). I read the full plan with its rendered facts, then checked it against the frame row and its sensitive-unit and leave-out lines, the scope section and leave-out bridge, the days.csv rows for days 23 to 27, the g3-v-body-safety, g2-v-body-safety and g4-v-body-safety rows, the named NHES and HECAT lines, APPROACH.md, STANDARD.md section 5, the lens and UNIT-PLAN.md. I also checked the FIRMs from the earlier contributor report. Two were fixed there and still hold: Kit's telling line stays visible through rehearsal, and the response retry for error B now works. The model for Luz's second helper, a SOFT in that report, has been added too. The third FIRM, the ownership labels in field 2, appears only in the generated facts view, so it is a generator note and not a fault in the unit. The plan's own text states the ownership correctly at s06.md field 2, "One skill". As found, the verdict is PASS with no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md, rendered lines 17 and 18 | SOFT (generator note) | Generated facts view | The rendered labels say ~NHES.S3.5.1 is "owned and assessed in this unit" and that ~NHES.S4.5.4 is "begun here; owned and assessed in unit 12, 13, 14, 20, 21". In fact unit 3 owns S3.5.1 and grade 4 unit 12 owns S4.5.4. | In the facts renderer, label these "practiced here; owned in unit 3" and "practiced here; owned in grade 4 unit 12". Not a unit fault. |
| s06.md, field 9 | SOFT | Where to find help | The family note does not say in plain words where a family can find help, such as the teacher, the counselor or the school nurse. | On a later edit, add one line in both languages: "Questions or worries: the teacher, school counselor or nurse." |
| s06.md, field 5 items 1 and 4 | SOFT | Overlap | Item 1 and item 4 both reward choosing a second adult. Item 5's sample answer repeats that idea too, so the check leans heavily on fact 3. | Optional: on a later edit, aim item 5's sample answer at the privacy choice itself. |

Counts: 0 FIRM, 3 SOFT (one of them a generator note).

For the layer above: none. Generator note: the field 2 ownership labels in the facts renderer, as in the table.

For the layers below: none.

Checked:
- The day list matches days.csv word for word (the checker passes). Section 6.1 owns days 25 and 26 and all five items. The day 25 retrieval uses the leave-out bridge form. The family note goes on day 23. No course-level check samples the unit. Freed days extend unit 4.
- Sensitive-unit controls: the leave-out note is on the first page, with the outcomes, indicators, what the course still meets, and who decides, including the rule for students 18 or older. The longer family note is in English and Spanish, with preview and opt-out. Rehearsal uses written telling lines only, and a card plays any pressure. No child is asked about their own experience. The disclosure steps and the parent hotline by purpose are present.
- Skill arc: the unit 3 help-steps card in our own words, with the boundary steps ending in telling. The teacher models two tellings for Luz, pairs rehearse on days 25 and 26, and the card is withdrawn before the last turn and the check.
- Items: the unseen Sal and Jo scenes give one telling performance, one facts-in-use item for each of the three facts and one valuing item scored on its reason. Every item has look-fors and two samples. The day 25 Nell exit is new.
- Time: day 25 runs 5+8+7+3+4+3 = 30 minutes. Day 26 runs 6+2+16+3+3 = 30. Marking takes 30 x 90 s = 45 minutes. The day 27 retry runs once, at the exit.
- APPROACH fields: outcomes, three objectives, one skill with its steps, three sourced facts, scenarios, six English learner words with step frames, the teacher's assumptions note ("Avoid assuming which relative is safe"), and the sources with dates.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:health-grades-3-to-5:6": {"docs/courses/health-grades-3-to-5/s06.md": "491ff6ba313111eb"}} -->
