STATUS: PASS
Line: unit health-grades-6-to-8 6

I read docs/courses/health-grades-6-to-8/s06.md in full, along with its plan_facts view. I judged it against the frame's unit 6 row, Models carried (influence-check, decision-steps), the Cross-subject math row and the year-end check, the scope-and-sequence unit 6 section and course-level checks, days.csv days 27 to 31, and the progression rows g6-fn-eating-patterns and g6-fn-decision-process with one hop each way. The day list matches days.csv word for word. Kinds, codes, retrieval days (27, 28, 29), the day 30 card withdrawal, the end check's shape (an unseen menu case, the steps, a label item, facts-in-use items and a valuing item) and the food controls all agree with the layers above. The food controls are: no good or bad foods, no calories or weighing, school meals named for everyone, and no tasting. The label arithmetic is right: 8 x 3/4 = 6 servings x 1/3 cup = 2 cups; 5 x 1/2 = 2.5 cups; 2 x 150 mg = 300 mg; $4 + $2 = $6. The day 29 and day 31 minutes add to 45. No FIRM was found. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:88-92 | SOFT | time not shown | Field 7 gives minutes only for days 29 and 31. Days 27, 28 and 30 have no arithmetic, and each holds a 10-minute retrieval or a model plus pair work. | Add one minutes line each for days 27, 28 and 30. |
| s06.md:15 | SOFT | fact to watch | HBO5 is glossed as "low-fat dairy". The plan cites the Dietary Guidelines 2025 to 2030, so the expert read should confirm that the dairy wording still matches the current guideline. Fortified soy milk in the day 27 case already avoids the issue. | At the expert read, check the dairy line against the 2025 to 2030 guidelines. |
| s06.md:54, :57 | SOFT | item overlap | The item 2 meets sample answers with water and added sugar, which is item 5's fact. A student may answer item 5 from item 2. | Fold sheet A so item 5 is on the second half, or point item 2's sample to the stew. |
| s06.md:25 | SOFT | APPROACH field | The teacher's-own-views note (assumptions about food and family, and one way to keep them out) is only implied in "Food sensitivity". | Add one line on the teacher's own food views. |
| s06.md:61 | SOFT | wording | "Use the day 29 individual exit to hear when the character needs the careful steps": S5.8.2 is unit 4's and is not scored here, so this line can be read as an extra score. | Say "for feedback only". |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (no section plan files exist for unit 6).
Generator notes (scripts/unit_skeleton.py): the field 4 skeleton table leaves out the day 28 retrieval of g6-phw-influences-interact that days.csv names. It gives g5-s-choose-safe-option as "this course, last day 24", but days.csv retrieves it on day 21.

Checked:
- The day list matches days.csv (script compare); unitplan.py check passes.
- Header kinds and weeks.
- Codes: NHES.S5.8.1 owned, ~S1.8.2 and S5.8.2 practiced; HBO1 to HBO9.
- Retrieval rows and prompts match the row models (the speak-up plan for g5-fn-help-others-eat-well).
- The math 6.RP.A.3 seam and its fallback.
- The card's one-day return on day 29 and its withdrawal on day 30.
- The end check: items, look-fors, two samples each, error letters.
- Self-checks on days 29 and 31.
- Food safety and sensitivity controls; the family note in English and Spanish.
- Field 10 sources and years.
- APPROACH fields: three objectives, the skill steps, four dated facts, situations, 8 words and sentence frames.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-6-to-8:6": {"docs/courses/health-grades-6-to-8/s06.md": "6209149bccb68b32"}} -->
