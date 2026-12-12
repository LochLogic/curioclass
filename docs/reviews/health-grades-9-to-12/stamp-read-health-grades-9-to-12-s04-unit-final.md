STATUS: PASS
Line: unit health-grades-9-to-12 04

Read cold: docs/courses/health-grades-9-to-12/s04.md in full with its plan_facts output, against the frame's unit 4 row, seams, models carried (help-steps and source-check first used here), sensitive-unit and safety lines, the scope's unit 4 section, course-level checks and shorter path, days.csv days 12 to 15 (plus days 17, 19, 20, 25, 29, 35, 71 and 79 for the handoffs), progression rows g9-phw-access-to-care and g8-phw-health-care-services, the health APPROACH, lens, UNIT-PLAN fields and DEFAULTS. The plan agrees with the layers above: one section, kinds, codes per day, the 7-minute retrieval on day 12, the 15-minute help-steps rehearsal and the candidate history scene on day 13, source-check first used and both cards withdrawn on day 14, self-checks on days 14 and 15, the 40-minute sitting, unit 3's retry on day 13 and its own on day 17, day 35 sampling both S3 codes. The check covers every part of each code, one facts-in-use item per fact (F1 item 1, F2 item 6, F3 item 7) and a valuing item scored on the reason; each item has look-fors and two samples. Day minutes sum to 45 on the main, 40-minute, 70-day and grades 10 to 12 paths. Confidential care stays a fact about rights with the school's state rule. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:18 | SOFT | handoff | "the source check for unit 6 day 20": days.csv retrieves unit 4's source-check card on day 19 (day 20 then rates sources with it). | "the source check for unit 6 days 19 and 20". |
| s04.md:14 | SOFT | approach field | Field 2 names the skill but does not write out the steps of help-steps or source-check; they appear only in field 4's table, the day list and U9's frames. | After "One skill, accessing reliable help (NHES 3)." add both step lists as the frame gives them. |
| s04.md:89-91 | SOFT | family note | The home task names no place to find help (APPROACH, Supports: every unit names where students and families can find help); unit 3's note does. | Add "Ask the school nurse or counselor for help." and "Puedes pedir ayuda al personal de enfermería u orientación escolar." |
| s04.md:110 | SOFT | exit | E14 judges only availability (printer, hours); nothing asks whether the information is trustworthy, though day 14 introduces source-check and item 4 scores it. | Add a second notice that contradicts the sun guide's offer and ask which to trust as well as which parts Jo can use. |
| s04.md:50 | SOFT | item | Item 8 (valuing) is coded NHES.S3.12.1 while its credited reason may be F1, which belongs to NHES.S1.12.9. | Code it "Valuing (F1 to F3)" without a single indicator, or list all three codes. |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none (section plans not opened)

Checked:
- Header, day span, section, kinds and day list against days.csv (word for word; unitplan.py agrees).
- Codes per day, HECAT.PHW.HBO10 and HBO11, standards text in nhes-2024.txt and hecat-topics.txt.
- Retrieval (field 4) against days.csv and the scope's earlier-row table; the grades 10 to 12 readiness on day 11 and moved goal slot against the scope's shorter path.
- Card handling: help-steps modeled day 12, pairs day 13, withdrawn day 14; source-check first used and withdrawn day 14; neither on day 15.
- Returns: days 17, 19, 20, 25, 29, 35, 36, 71 and 79 against days.csv.
- Check items: one ask, new case, look-fors and two samples, taught before assessed, facts-in-use per fact, valuing scored on the reason; arithmetic 5 + 4 + 9 + 6 + 6 + 4 + 4 + 2 = 40.
- Time on days 12 to 14, the 70-day fold-in, 40-minute and grades 10 to 12 paths, rehearsal (6 + 6 + 3) and marking.
- Facts F1 to F3 named with sources and dates; confidentiality framed as rights varying by state, no legal or medical advice.
- APPROACH fields: outcomes, three objectives, skill, facts, situations, words and frames, access, family note, disclosure steps, no personal questions.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-9-to-12:4": {"docs/courses/health-grades-9-to-12/s04.md": "18814e81d61e2145"}} -->
