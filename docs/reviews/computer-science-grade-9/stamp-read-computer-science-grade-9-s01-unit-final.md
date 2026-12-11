STATUS: FAIL
Line: unit computer-science-grade-9 1

Read docs/courses/computer-science-grade-9/s01.md in full with its facts from data (plan_facts.py), against the frame's unit 1 row, Seams, Models carried, Course order, Devices, Safety and Costs lines; the scope and sequence's unit 1 section, bridge paragraph, shorter path and course-level checks; days.csv days 1 to 13; progression rows g9-structures-program, g9-design-with-structures and g8-text-project; the CSTA statements for HS-PRO-VD-16 and HS-ALG-PS-01; APPROACH.md, the lens, UNIT-PLAN.md and AGENTS.md. The unit is sound: the read, modify, make arc, the shelter anchor and its withdrawal, the four unplugged days (3, 5, 7, 8), the device days (2, 4, 6, 11) with their safety and four-ways lines, the readiness check on day 1 and every retrieval match the layers above, and every program shown traces to the keyed answers. Two FIRMs were found and fixed: a check stem that gave away the read-is-not-removal error, and a reteach that did not fit its minutes. PASS after fixes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:112 | FIRM | item gives away answer | Item 1b asked for "the tile value still in slot 0 after the read"; "still" tells the student the slot keeps its value, so error D (a read empties the slot) cannot show. | Prompt now reads "recording `saved` and what slot 0 holds after the read." |
| s01.md:78 | FIRM | minutes | Day 2's whole-class reteach was "the warm-up and first five minutes for two five-minute repairs": day 2's warm-up is the 3-minute retrieval (days.csv), so 3 + 5 = 8 minutes held 10 minutes of repairs, taking 2 minutes from a device day already budgeted to 3 + 4 set-up and save plus four worked operations. | "two five-minute repairs" changed to "two four-minute repairs" (4 + 4 = 8). |
| s01.md:212 | SOFT | tool link | Field 8 links data/instruments.csv, not the course's TOOL-ASKS.md that APPROACH field 8 names; the course has no TOOL-ASKS.md yet. | Link TOOL-ASKS.md once it exists (unit 2 says "still to make"). |
| s01.md:212 | SOFT | tool job | The step-through on days 2 and 4 traces worked examples, closer to "show why" than "practice with feedback". | Name the day 2 and 4 use "show why", the day 6 and 11 tests "practice with feedback". |
| s01.md:24 | SOFT | evidence | The "write a short text program" part rests only on item 6's build, which was first made on day 11 and had written feedback on its design, not on the build itself. | Also cite item 2 (three written lines) for that part. |
| s01.md:74 | SOFT | item strength | R2 (write the two entries in stored order) is close to copying line 3 of the listing. | Ask for the entry at index 1 instead. |
| s01.md:55 | SOFT | form | Unit 1's field 4 opens "Given:" where UNIT-PLAN names "Start-of-year check:" for unit 1; the gate accepts either. | Optional: open with "Start-of-year check:". |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none. (Course-level, for the lead: docs/courses/computer-science-grade-9/TOOL-ASKS.md does not exist yet.)
For the layers below: none (no section plans exist yet). Generator note: none for this unit.

Checked:
- Header kinds (7 understanding, 1 fluency, 3 application, 1 check, 1 respond) against days.csv; day list matches (gate).
- Sections 1.1 days 1 to 6 and 1.2 days 7 to 13, codes per day, assess days 1 (readiness), 12 (end), 13 (readiness for unit 2).
- Day 1 minutes 5 + 3 + 6 + 17 + 4 + 10 = 45 and the 40-minute path 4 + 6 + 17 + 3 + 10 = 40, as days.csv.
- Readiness items R1 to R4 against days.csv (variable, list, loop, procedure); program traced (12; 31, 37; 31, 37; 24).
- Retrieval openers days 2 to 11 against days.csv notes; arithmetic (44, 33 via 6, 17, 33; 39).
- Kiln items 1a to 2 traced (14; 14 and 14; 14, 29; kiln[2] after append); panel bug (panels[4] out of range, len - 1); item 6 sample program output F2, F9, not found.
- Day 12 sitting 2 + 8 + 4 + 15 + 10 + 1 = 40 inside 45, matching days.csv's 40 and scope's item minutes; 40-minute 35.
- Days 6, 10, 11 and 13 minute budgets and their 40-minute versions; marking 30 x 75 s + 15 x 90 s = 60 min; station rounds cover 15 pairs.
- Scored design: drafted day 10, written feedback day 10, revised day 11, scored day 12.
- APPROACH field 2 (parts by verb, limits, practices by code, anchor shown, withdrawn and first independent use, unplugged days counted), fields 5, 6, 8 (devices per pair, supplies, cost $6, technical staff line), 10.
- Safety on device days (cords, two hands, screen break, no accounts or generated-text tools, invented data); no em dashes, US spelling.
- unitplan.py check: PASS on s01.md before and after fixes.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s01.md:112, item 1b prompt: "the tile value still in slot 0" replaced by "what slot 0 holds".
2. s01.md:78, day 2 reteach: "two five-minute repairs" replaced by "two four-minute repairs".
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-9:1": {"docs/courses/computer-science-grade-9/s01.md": "a8b52633cfbb8a57"}} -->
