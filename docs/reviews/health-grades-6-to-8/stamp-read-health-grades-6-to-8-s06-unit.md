STATUS: FAIL
Line: unit health-grades-6-to-8 6

I read the full unit plan with its generated facts against the frame, scope and sequence, five day rows, progression handoffs and health planning requirements. All five day-list rows matched the ledger word for word. The read found six hard faults. Five could be fixed in the plan. Day 29 still renders a practice indicator as unit-owned, which conflicts with the frame and requires a ledger correction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv:30, s06.md:124 | FIRM | Indicator ownership | Day 29 carries bare NHES.S5.8.2. The generated facts therefore list it as owned with no unit 6 assessment. The frame assigns it to unit 4, day 20 already assesses it, and the unit 6 progression row owns NHES.S5.8.1. | In the day 29 codes cell, change NHES.S5.8.2 to ~NHES.S5.8.2. Refresh the copied day row and read the resulting plan again. |
| s06.md:47 | FIRM | Unsupported key | Items 2 and 5 used reduced added sugar as a reason for switching drinks. The menu never established whether this stand adds sugar to its punch. | Give the stand's ingredients in case A so students can use the drink fact. |
| s06.md:49 | FIRM | Repeated assessment case | Jules's early bus and portable cart breakfast repeated Jo's practiced bus breakfast and take-along solution. | Set case B at a chess meet with a morning setup shift and a noon break. Ask item 4 about eating before the doors open. |
| s06.md:21 | FIRM | Teaching before assessment | The required day 30 model stopped at adding variety. Students had to supply the new link from the decision step to a health effect themselves. | Model asking about fillings, comparing two orders and explaining what varying the fillings could mean for nutrient intake over time. |
| s06.md:85 | FIRM | Wrong error assignment | Error C described ranking a taste or citing price. The keyed responses about two portions giving variety and chess players always eating buns did neither. Two flatbreads also exceeded Kit's budget, so that answer mixed two errors. | Define C as a reason missing the relevant food fact. Make the item 3 counterexample affordable so it isolates that error. |
| s06.md:92 | FIRM | Unsupported scoring decision | A student could pass the decision and label scans, miss the breakfast and valuing items, and still be called secure on all four error groups before those answers were read. | Use exit evidence and a targeted check scan for one provisional practice assignment. Finish individual scores after class and send practice for needs first seen then. |
| s06.md:45 | SOFT | Prompt order | On the same sheet, item 5 suggested a specific drink comparison students could borrow for item 2. | Fold sheet A so students complete items 1 and 2 before opening the fact questions. Fixed on the assessment directions line. |
| s06.md:102 | SOFT | Home task | Both versions ask families to discuss Jo's cart options without telling them what the cart offers. | Send the day 27 cart card with both versions of the note. |

Counts: 6 FIRM, 2 SOFT.

For the layer above: In data/plans/health-grades-6-to-8/days.csv, day 29, change the codes cell from NHES.S5.8.2 to ~NHES.S5.8.2. The owner is g6-t-when-careful-decision in unit 4. The rehearsal goal, day 20 assessment and day 31 assessment already agree with the frame.
For the layers below: none.

Checked:

- Compared section 6.1, days 27 to 31, kinds, skills, assessment flags, school days and verbatim day-list fields. Day 27 retrieves grade 5 snack planning, day 28 retrieves unit 4's influence check and day 29 retrieves grade 5 safe-option comparison. Unit 6 has no separate readiness check. Verified the math lean, the day 37 log, the day 47 year-end sample, day 78 and the grade 9 handoff.
- Checked the NHES actions and HECAT food outcomes 1 through 9. Traced the five decision steps through modeling, two menu rehearsals with peer feedback, card withdrawal on day 30 and the independent check. Reviewed four individual exits and seven check items, including their look-fors and both anchors.
- The day 31 ledger goal is “End-of-unit check: an unseen menu case, work the decision steps and explain the effect on health; read one label item.” The frame requires “unseen menu case, work the decision steps and explain the effect on health; read one label item; valuing item.” Both cases still serve section 6.1. Item 2 measures the health explanation, four items use the four facts, and item 7 scores the character-based reason.
- Checked the dated nutrition references against the [CDC food module, pp. FN-1, FN-6 to 7 and FN-40](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_fn.pdf), the [2025 to 2030 Dietary Guidelines](https://www.realfood.gov/documents/DGA.pdf) and the [FDA serving-size guide, August 2023](https://www.fda.gov/media/135305/download). Recalculated the soup example (300 mg in the shared pot), fruit-carton exit (2½ cups), chickpea check (2 cups) and response carton (2¼ cups).
- Day 29 fits 15 simultaneous pairs in 45 minutes (10 + 8 + 16 + 7 + 4). Day 31 fits 45 minutes (2 + 18 + 12 + 5 + 7 + 1), including a 30-minute sitting. One targeted answer per paper takes 10 of the 12 minutes on sheet B. The label scan takes 3 of the 5 self-check minutes. Full marking is budgeted separately at 90 minutes for 30 students.
- Checked the objectives, materials, family task in both languages, school-adult option, private self-checks, disclosure route and food safeguards. All food choices belong to characters. Students can change cases quietly, and school meals are offered to everyone. The food sensitivity flag does not make the unit removable.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 gives the punch ingredients that support the drink comparison.
2. Field 5 gives Jules an unseen chess-hall case and a matching breakfast question and key.
3. Field 2 models the full day 30 explanation before independent practice.
4. Fields 5 and 6 align the food-reason examples with error C.
5. Field 7 distinguishes the practice assignment during class from the full score and follow-up after class.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL. The day 29 ownership conflict remains.
<!-- read-hashes {"unit:health-grades-6-to-8:6": {"docs/courses/health-grades-6-to-8/s06.md": "cb9c0ad9aeb1d71b"}} -->
