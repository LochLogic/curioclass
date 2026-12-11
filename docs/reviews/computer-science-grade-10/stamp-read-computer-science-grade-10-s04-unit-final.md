STATUS: FAIL
Line: unit computer-science-grade-10 04

Read cold: docs/courses/computer-science-grade-10/s04.md in full with its plan_facts output, against the frame's unit 4 row and every frame line naming unit 4 (devices, paper path, safety, costs, sensitivity, cross-subject, models carried, readiness table, both course-level checks, For the lead), the scope's unit 4 section, "Every day" and course-level checks, days.csv days 31 to 43 plus 52, 59 and 63, the progression rows g10-clean-text, g10-verify-consistency, g10-visual-data, g9-data-dictionary, g9-simulate-data and g11-multivariate-viz, the CSTA statements for HS-DAT-DC-21 to 24 and HS-DAT-DI-25, the computer science APPROACH unit fields, the lens, UNIT-PLAN.md and the AGENTS.md bullets. There is no DEFAULTS.md for this course, and the plan does not claim one. The day list matches days.csv word for word. Kinds, codes, skills, school days, weeks, the readiness day (31), retrieval days, the end test (40) and the respond day (41, with unit 5's readiness) all match the layers above. Every cleaning trace, chart point, item key and sample answer was traced and is correct. The day 40 minutes fit: 3+2+16+2+16+2+4 = 45. Day 41 fits: 5+10+12+8+10 = 45. Day 31 fits: 2+3+3+2 = 10. As found, the read had one FIRM: error letter E did not describe the wrong answer filed under it.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:120 | FIRM | key | Error E read "Splits a slash name on a comma", but the day 35 falls-short answer filed under E splits a plus name on a slash (s04.md:101). UNIT-PLAN field 6 files a wrong answer only under a letter whose text describes it, and the frame's candidate key names "a split on the wrong mark". | E now reads "Splits a combined field on the wrong mark" (done). |
| s04.md:64 | SOFT | wording | "save and switch at minute 22", but 3+2+16 puts the switch at minute 21. | "save and switch at minute 21". |
| s04.md:70 | SOFT | item | Item 1, `upper(trim(" e a "))`, repeats the form of the worked `" a b "` and the day 33 exit `" q r "` with new letters only, so a student can pass it by template. | Reverse the nesting or add a third character, for example `trim(upper(" e a b "))`. |
| s04.md:26, :99 | SOFT | wording | Section 2 says day 39 withdraws the garden chart, but day 39's practice annotates the garden chart. | "After pairs annotate the garden chart, withdraw it and interpret a fresh one." |
| s04.md:136 | SOFT | field 7 | The marking step does not use UNIT-PLAN field 7's set wording ("Students mark the short items against the key...") and does not say why it differs. | Quote the set marking line for item 1 and keep the 2 minutes per student for the judged items. |
| s04.md:144 | SOFT | field 8 | `code-editor` has no tool-ask link. The course has no TOOL-ASKS.md, and only `scatter-plot` links frame "For the lead" item 5. | Add the same frame.md#for-the-lead link to the code-editor line. |
| s04.md:140 | SOFT | ownership | Unit 5's readiness items and keys are written here. Unit 5's field 4 owns them, so they can drift apart once s05.md is written. | Keep them as given, and copy them into s05.md field 4 when it is written. |
| s04.md:92 | SOFT | exit | The day 32 exit (grade 15 against 9 to 12) tests a range rule on the hook day for HS-DAT-DC-23. It is defensible as g9-data-dictionary retrieval but is not cleaning. | Optionally ask which dictionary rule a garden row breaks. |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none
For the layers below: s05.md field 4 (not yet written) should carry the unit 5 readiness items given on day 41 with the same keys. Section plans should use E's new wording ("a split on the wrong mark").

Checked:
- Day list against days.csv (all six columns, days 32 to 41), header counts, school days and weeks against the calendar formula
- Skills, codes, `~` sample on days 38 and 39, assessed days, readiness on day 31 and the unit 5 readiness on day 41, retrieval days and their rows against `retrieves`
- Seams: unit 2 test-case retrieval (day 33), unit 5 day 43 dictionary retrieval, day 52 portfolio, day 59 data selection, day 63 sample with HS-DAT-DC-23 carried unscored
- Anchor table and slips (G1 three ways, G3 2099 against slip 2009, G2 month/day/year to 2007-03-04), cleaning traces, chart points (1,2), (2,4), (3,5)
- Item 2 forms A and B, the falls-short D, item 3 K1 to K4 catches and misses, all exit keys and practice cards, day 41 retry
- Device days, four paths, pair roles, safety lines, no accounts, no generated text, invented data, $3 printing cost, unplugged count (4, plus day 41)
- APPROACH fields 2, 5, 6, 8 and 10; practices CT6, CT7, CT9 and HCD11; limits; six taught words; house style
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s04.md:120, error E reworded from "Splits a slash name on a comma" to "Splits a combined field on the wrong mark".
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-10:4": {"docs/courses/computer-science-grade-10/s04.md": "fbfaf6eaf5b03a8b"}} -->
