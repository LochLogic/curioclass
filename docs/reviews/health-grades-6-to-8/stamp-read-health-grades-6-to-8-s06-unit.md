STATUS: FAIL
Line: unit health-grades-6-to-8 6

I read s06.md in full with its rendered facts, the grade 6 frame and scope, the five day records, the two placed progression skills and their handoffs, and the health planning guidance. As found, the day list was intact and the teaching and assessment fields were still a starter. Six faults were repairable in the plan. The remaining fault is visible whenever the plan is rendered with its data. Finding locations below refer to the text as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:5 | FIRM | Course schedule | The header says about one meeting a week and gives “Unit 6” as the only title. The scope places three meetings every two weeks. | Use the frame title and the scope's cadence, retaining school days 90 to 104 and weeks 18 to 21. |
| s06.md:10 | FIRM | Instruction | Fields 2, 8 and 10 leave no usable model, practice menus, invented label or sourced decision facts from which to teach the assigned goals. | Supply the four facts and sources, tie the food outcomes to the teaching days, model and rehearse the card on day 29, withdraw it on day 30 and specify the print materials. |
| s06.md:35 | FIRM | Retrieval and handoffs | The only prompt is blank. The plan cannot elicit the prerequisites named for days 27, 28 and 29. | Give a prompt, evidence and same-day repair for inclusive food choices, linked influences and safe-option comparison. Place the earlier units, math lean, year-end sample and later handoffs in field 3. |
| s06.md:44 | FIRM | Evidence | The assigned day 31 explanation has no item or key. The label and valuing items and evidence for days 27 to 30 are also absent. | Write two unseen cases with seven items, the four teaching-day exits, the evidence expected and contrasting sample answers. Score the reason for a choice, with all items owned by 6.1. |
| s06.md:64 | FIRM | Marking and response | A blank error register and response instruction leave the teacher without a way to mark the check or respond within the unit's 45-minute period. | Connect errors A to D with repair tasks. Budget the check, private self-check, teacher sorting and concurrent group response, and state the after-class marking load separately. |
| s06.md:72 | FIRM | Family task and food sensitivity | Day 27 sends a bilingual task home, but field 9 supplies no note in either language. There is no usable family task or private help route in that field. | Add parallel English and Spanish notes about Jo, a chosen adult including a school adult, a case swap and private help. Give the teacher the food and disclosure controls in field 2. |
| s06.md:86 | FIRM | Indicator ownership | Day 29 prints bare NHES.S5.8.2. The rendered field 5 calls it owned here. Frame rows 4 and 6 and the progression place ownership in unit 4, where day 20 assesses it. The unit 6 food decision row owns NHES.S5.8.1. | Change the day 29 codes cell as specified below. Keep the day list synchronized and rerun the contributor read. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: In data/plans/health-grades-6-to-8/days.csv:30 (course day 29), change the codes cell from `NHES.S5.8.2` to `~NHES.S5.8.2`. Preserve the day 29 goal, skill and retrieval. This marks rehearsal of the unit 4 indicator and lets the rendered field 5 identify unit 6's ownership correctly. After the data edit, synchronize the day 29 plan row.

For the layers below: none.

Checked:

- Compared all six displayed day-list cells on each of the five days with the CSV, including notes, and checked the skills, section, assessment and retrieval columns separately. The scope and frame place the mid-year check before this unit and its year-end sample on day 47.
- Checked the named NHES indicators, HECAT food outcomes 1 to 9, the grade 5 prerequisites, the grade 6 math lean and the grade 7 and 9 progression handoffs. No course DEFAULTS.md was present.
- Checked the facts and the label calculation against the sources in field 10. Three quarters of eight one-third-cup servings is two cups. Checked that all assessment cases are fictional, that alternative choices can earn credit and that self-checks stay private.
- Checked the five decision steps, day 30 model, removal of the card, two unseen cases, four facts-in-use items and one valuing item. Day 29 totals 10 + 8 + 16 + 7 + 4 = 45 minutes. Day 31 totals 2 + 18 + 12 + 5 + 7 + 1 = 45 minutes. Initial sorting fits inside independent work and self-check time. Full marking is estimated separately at 30 × 3 = 90 minutes after class.
- The initial unitplan.py check reported TODO lines, the missing Spanish note and the missing goal map on s06.md. The final check printed PASS for s06.md and no lines naming a unit 6 section file.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Restored the title and corrected the meeting cadence in the header.
2. Wrote the teaching arc, worked examples and limits in field 2, with print supplies in field 8 and dated sources in field 10.
3. Supplied the handoffs and three retrieval tasks in fields 3 and 4.
4. Wrote and solved the check and exits in field 5, including scoring anchors and accommodations.
5. Connected errors to responses and checked the minutes for 30 students in fields 6 and 7.
6. Wrote the two day 27 family notes in field 9 and the privacy and food-sensitivity controls in field 2.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL. The day 29 ownership conflict remains in the source data.
<!-- read-hashes {"unit:health-grades-6-to-8:6":{"docs/courses/health-grades-6-to-8/s06.md":"52eecaf4eb42285e"}} -->
