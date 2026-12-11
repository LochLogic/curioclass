STATUS: FAIL
Line: unit computer-science-grade-7 05

I read s05.md in full, with its plan_facts view, against the frame's unit 5 row, Seams, Day kinds, Evidence, Safety and Sensitivity lines, the scope's unit 5 section and session rules, days.csv days 43 to 54, and the progression rows g6-packets, g6-cia-practice, g6-compare-systems, g6-devices-industry, g7-internet-resilience, g7-cia-effects, g7-access-differences and g7-system-requirements (plus their grade 8 hands_on rows). The day list matches days.csv word for word. I traced every network item and exit, and every time budget adds to 45 or 40. One FIRM: the scope says "every session from day 2 on opens with a three-minute retrieval trace ... the `retrieves` column names the row", and days.csv day 48 retrieves g7-internet-resilience, but the plan gave day 48 no retrieval opener (no retrieval row, and U6 opened with four minutes of source orientation). I fixed it in the unit plan. Verdict as found: FAIL; after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:57-66, 209 | FIRM | layers above (scope line 9, days.csv retrieves) | Day 48 has no three-minute retrieval of g7-internet-resilience, though days.csv names it and the scope requires an opener every session | Added retrieval row 48 (library map, south router stops, trace the surviving path through north) and changed U6 day 48 to "Three-minute resilience trace (field 4), then one minute to read the case dates ... (3 + 1 + 12 + 5 + 20 + 4 = 45)" |
| s05.md:59 | SOFT | wording | Day 45 retrieval asks "What is printed after the loop?" but the program prints nothing | "What is total after the loop?" |
| s05.md:134 | SOFT | APPROACH field 8 | No TOOL-ASKS.md link, and none exists for this course; the plan points to the scope's tool notes instead | Link TOOL-ASKS.md once it exists |
| s05.md:69 | SOFT | time | The 40-minute sitting gives 10 minutes per item, against days.csv's "about 12 minutes per id" (but it is consistent with the scope's 40-minute rule of about 30 minutes) | none needed; optionally cite the scope's 40-minute rule |
| s05.md:152 / U3 48 | SOFT | sources | Day 48's exit uses the House report and the State Department notice. The OIG reporting that the frame and days.csv name sits only on the teacher sources | Optionally name the OIG card in the day 48 exit |
| s05.md:50 | SOFT | wording | "Use grade 6's paper models below" points to nothing below | "Use grade 6's paper models" |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: none from this read (I did not open the section files). The generator's skel for field 5 reads days.csv's "about 12 minutes per id" as "The note budgets its own minutes (12 minutes)", which would budget the whole sitting at 12. That is a generator note for scripts/unit_skeleton.py, not a fault in the unit.

Checked:
- Day list against days.csv (all 11 rows exact). Kinds, codes, skills and the retrieves column per day.
- Frame row 5: anchor, sessions 44 to 52, Out list, the end-of-unit content, the candidate on day 46, tools, practices IC3, CT6, HCD12 and HCD10, the models-carried table, safety (yarn, cords) and sensitivity (health steps on days 47, 48 and 52).
- Readiness on day 43 (four slips, codes match the progression, 1 + 8 + 1 = 10). The day 44 bridge is 3 + 3 + 2 + 1 + 1 = 10.
- Traces: end-test item 1 (P reaches W by P–Q–T–U–W, Y is cut off) and exits 44, 45, 46, 51 (A uses 3 fewer units). Retrieval arithmetic (6, 10, 16; 5 to 3).
- Time: U6 days 44 to 52, day 46 stations (5 × 5 + 4 = 29 within 31; 5 × 4 + 4 = 24 within 26), day 53 (4 + 36 + 3 + 2 = 45; 40-minute version 40), day 54 (45 and 40).
- Facts: FCC 25-62 effective February 20, 2026 and the FY 2025 hotspot ineligibility (Federal Register, fetched). Census 2021 broadband at 87% rural and 91% urban (release fetched). OPM source dates are consistent with the known record.
- Comes back: grade 8 unit 1 (grade 8 frame) and day 63's NT-35 item.
- unitplan.py check: PASS.

Not checked: section plans, days, items. Not checked: the NTIA 2012 figure-10 values (66% and 76%).

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s05.md field 4 retrieval table: added a day 48 row (unit 5 network resilience trace). s05.md U6 day 48: added the three-minute opener and rebalanced the minutes to 3 + 1 + 12 + 5 + 20 + 4 = 45.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-7:5": {"docs/courses/computer-science-grade-7/s05.md": "f1b37676c4c41874"}} -->
