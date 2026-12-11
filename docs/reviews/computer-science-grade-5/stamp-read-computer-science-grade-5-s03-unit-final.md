STATUS: FAIL
Line: unit computer-science-grade-5 3

Read docs/courses/computer-science-grade-5/s03.md in full with its data facts (plan_facts.py), against the frame's unit 3 row, Models carried, Seams, Evidence, Devices and mid-year check row, the scope and sequence's unit 3 section and course-level checks, days.csv days 11 to 19, the four owned progression rows (g5-variables-use, g5-systematic-debug, g5-remix-program, g5-team-project) and their assumes and hands_on rows, the five CSTA statements, APPROACH.md, UNIT-PLAN.md and the lens. The plan agrees with the layers above: the day list matches days.csv word for word, kinds sum to 5 Understanding, 1 Fluency, 1 Application, the day 17 record and the day 18 check follow the frame, and every retrieval matches the `retrieves` cells. Every program and item was traced and every minute budget adds to 40 (or 30 on the short path). One FIRM was found: item 2's key rejected a valid repair. It is fixed. Verdict as found: FAIL on one fault. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:52 | FIRM | wrong key | Beacon Booth: the booth must ring on the first press (0, plus 2, ring at 3). Changing the update to plus 3 also makes one press ring and replaces one instruction, but the look-fors accepted only "a repair to the decision", so the key would mark a correct fix as a miss. | Look-for now reads "a repair that makes one press ring (the decision changed to 2, or the update changed to plus 3)". Done. |
| s03.md:80 | SOFT | exit key | Day 13 pulley exit has the same two-fix shape: changing the start to 3 also rings after two turns. "Both identify the target to change" reads as the only answer. | Add "or the start to 3" to the accepted repair. |
| s03.md:96 | SOFT | error register | K ("inaccessible but accurate file called integrity") is said to be met on day 17, but day 17's retrieval meets the reverse confusion (an integrity case called availability). | Say K is met in unit 1, or add the reverse case to the day 17 repair. |
| s03.md:107 | SOFT | field 8 | APPROACH field 8 asks for a link to the course's TOOL-ASKS.md. The plan links data/instruments.csv instead, and the course has no TOOL-ASKS.md yet. | Link TOOL-ASKS.md once it exists. |
| s03.md:64 | SOFT | time | Day 16: with one device per trio, a seven-minute author turn must cover building the part and writing its inline comment. It is tight but possible, since notes are written off the device. | Say the note is written on paper while others are at the keys. |
| s03.md:60 | SOFT | layer drift | The supplied-shell draft starts during day 16's author turns. The frame and days.csv place the shell modification on day 17 only. This adds to the frame without contradicting it. | Leave as is, or say day 16 is optional preparation. |
| s03.md:22 | SOFT | field 2 | APPROACH asks for the day students first build alone. The Carried line gives days shown and withdrawn but not the first solo build (day 16's component). | Add "first built alone on day 16". |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none. Generator note (scripts/unit_skeleton.py, not a fault in the unit): the generated field 5 line "Owned codes on no assessment day of this unit" lists E5-PRO-VD-06, E5-PRO-PD-04, E5-PRO-PD-05 and E5-PRO-RD-07, although days.csv day 18 (assess = course) assesses all of them as this unit's end-of-unit assessment. The generator does not count a course-level check that stands for the unit. Also, the generated field 2 lines print the CSTA statement text, which STANDARD.md says plans never quote.

Checked:
- Day list against days.csv, field by field (school day, kind, goal, codes, note): exact.
- Header day span and kind counts; sections and days; retrieval rows and days per the `retrieves` column.
- Frame unit 3 row, mid-year check row, Evidence (day 17 record scored after day 16 build and day 17 revision), Devices (VD-06 part met without a device), Safety (two hands, cords), the sensitivity line (pretend password).
- Traced: anchor score game (target 0 silent, target 2), retrieval counters, Token Tray (4, 7, 7, Ready), Beacon Booth, Ribbon Counter (target 4 on second tap), Comet Gate (1, 3, 5), the day 11 to 14 exits.
- Minute sums: days 11 to 17, day 18 (3+20+10+3+4), day 19 (40), the 30-minute path (30 and 30).
- Every teacher-judged item has look-fors with meets and misses samples. Accommodations line present.
- APPROACH fields: parts in own words, limits, practices by code, carried, unplugged count, tools, devices, technical line, sources and partial base.
- unitplan.py check: PASS.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s03.md line 52, item 2 look-fors: a repair is now accepted whether it changes the decision to 2 or the update to plus 3.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-5:3": {"docs/courses/computer-science-grade-5/s03.md": "939fcdcccbed60ba"}} -->
