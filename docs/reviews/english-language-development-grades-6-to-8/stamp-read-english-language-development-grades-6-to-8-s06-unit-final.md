STATUS: PASS
Line: unit english-language-development-grades-6-to-8 6

Read cold: s06.md in full with its plan_facts view, against the frame (unit 6 row, claim chart seam, cross-subject rows 369 and 370, grade 6 year-end check), the scope (unit 6 section, readiness table, band rules, course-level checks), days.csv rows 101 to 115, progression rows g5-ss-argue, g5-si-argue, g6-ss-argue, g6-si-argue, g7-ss-argue, the ELD approach, lens, UNIT-PLAN fields and the WIDA words for the three codes. Verdict as found: PASS, no FIRM. The day list matches days.csv word for word; kinds (4/2/6/2/1), host (social studies grade 6 unit 8 alongside, unit 2 retrieved), retrieval on day 102 (g5-ss-argue, g6-la-argue, ss6-changing-interpretations) and the SI argue review on day 108 match; withdrawal days follow the scope rule (5 and 6 on day 106 after the first application day 105; 3 and 4 and the cloze on day 112); end-test and respond-day minutes add up; the items use new invented texts, each has look-fors and two samples per level.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:90 | SOFT | codes vs days.csv | Item 2 (the talk task, SS Argue expressive) runs on day 113, but days.csv codes day 113 Interpretive only, though its own goal names the talk task. The plan follows the frame, scope and the day's goal. | Layer above (see below). |
| s06.md:99 | SOFT | time | Day 113's first ten minutes hold a sill warm-up, card 1 read twice, a recorded comparison, a partner retell and a 2-minute card 2 preview; it fits only because the comparison continues during the interviews. Saying the comparison to a partner mid-check also blurs the individual sample. | Drop the sill warm-up on day 113 and drop "then say it to a partner". |
| s06.md:113-117 | SOFT | error register | Three errors only; none covers the taught sentence forms ("According to ___", "However, ___ claims") such as a missing attribution or "however" used without contrast, and no transfer reason is named. | Add a D for attribution dropped or "however" without contrast. |
| s06.md:101 | SOFT | security | Day 113 speakers see card 2 a day before day 114 speakers; low risk, but say card 2 is collected after each interview. | Add "Collect card 2 after each turn." |
| s06.md:7 | SOFT | header | The header omits the retrieved host unit (social studies unit 2), named only in field 3 and 10. | Optional: add "unit 2 retrieved". |

Counts: 0 FIRM, 5 SOFT.

For the layer above: data/plans/english-language-development-grades-6-to-8/days.csv day 113 codes: change "~WIDA.ELD-SS.6-8.Argue.Interpretive" to "~WIDA.ELD-SS.6-8.Argue.Interpretive; ~WIDA.ELD-SS.6-8.Argue.Expressive" (its goal includes the talk task "argue to the teacher"), and day 114 likewise keeps Expressive for both the talk and the writing (no change).
For the layers below: none.

Late leans: none in this unit's files.

Checked:
- Day list vs days.csv (scripted compare: 15 rows, no drift); kinds, codes, school days.
- Frame row 6, scope unit 6, retrieval day 102, SI review day 108, unit 7 day 116, year-end day 158, unit 14 day 265 (days.csv retrieves g6-ss-argue).
- Handoff claims against g5-ss-argue (corroboration) and g5-si-argue (defending a group plan).
- Withdrawal days against the scope's entry-point rule.
- Items 1 to 3 and samples against cards 1 to 3.
- Minutes: day 113 10+30+5=45; day 114 5+35+5=45 (33 minutes for each interviewed writer); day 115 4+32+9=45; marking 30 x 2 = 60 a day.
- APPROACH fields 1 to 10, sensitivity (faith traditions as history, no personal stories, translation never asked), family note EN/ES, host-teacher note.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-development-grades-6-to-8:6": {"docs/courses/english-language-development-grades-6-to-8/s06.md": "4455471cb5fd8fbe"}} -->
