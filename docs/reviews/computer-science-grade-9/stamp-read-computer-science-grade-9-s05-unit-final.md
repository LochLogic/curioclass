STATUS: PASS
Line: unit computer-science-grade-9 05

Read docs/courses/computer-science-grade-9/s05.md (Unit 5, What the system does for us, days 44 to 54) cold, with its plan_facts view. I judged it against the frame (unit row, seams, carried models, costs, safety and sensitivity lines), the scope-and-sequence unit 5 section, the course-level checks and the shorter path, days.csv rows 43 to 64, and the progression rows g9-operating-systems, g9-device-limits, g9-network-sketch and g9-security-measures, one hop along assumes and hands_on (g8-choose-a-system, g8-network-failure, g8-cyber-attacks, g10-network-diagram, g10-network-of-networks, g10-breach-causes). The plan agrees with the layers above. The day list matches days.csv field for field (checked by script). Every keyed numeric item traces correctly. The end test fits its day and the 38-minute note. The safety and security controls match the frame. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-9/s05.md:14 | SOFT | practice placement | "On days 47 and 48 state criteria first (CT6...)". days.csv and scope place CT6 on day 47 only. | "On day 47 state criteria first (CT6, define limits), and carry them into day 48" |
| docs/courses/computer-science-grade-9/s05.md:164 | SOFT | field 8 supplies | The frame's unit 5 printing cost ($6: operating system card set, network diagram, measure cards) is not stated. Only the board's $25 appears. | Add "Printing about $6 (frame estimate)" to the supplies line. |
| docs/courses/computer-science-grade-9/s05.md:143 | SOFT | error register | Error H (digital control used for physical removal) is "met on day 51". The digital versus physical split is first taught in day 50's placement. | "met on day 50" |
| docs/courses/computer-science-grade-9/s05.md:78 | SOFT | one ask | Part 1a asks students to label three pieces and also explain device turn-taking, so it holds two asks. | Keep only the label. The turn-taking point is already covered by 1c and 1d. |
| docs/courses/computer-science-grade-9/s05.md:40 | SOFT | readiness routing | Item 2 (the energy and scanner trade-off) serves day 47's requirements work more than 5.1. The frame retrieves g8-choose-a-system on days 44 and 47. | Set "Serves section" to 5.2. |
| docs/courses/computer-science-grade-9/s05.md:170 | SOFT | family note | The line for students 18 or older reads oddly in a grade 9 note. It is harmless. | Leave it if it is the course template. Otherwise drop the sentence. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none found. Section plans were not opened.

Checked:
- Day span 44 to 54, sections 5.1/5.2/5.3 and their days, kinds, goals, codes and notes against days.csv (script comparison, all match). Unplugged days 44, 45, 49 and 50, and device days 46, 47, 48 and 51 match the scope.
- Standards HS-SYS-HW-29, HW-30, SE-31 and ~NT-34, and readiness codes ~MS-SYS-HW-30, ~MS-SYS-NT-35 and MS-SYS-SE-33, grepped in csta-2026-statements.txt. Part splits and limits agree with the frame's "Out" and the progression notes.
- Readiness check on day 43 in the last 10 minutes (1 + 8 + 1 = 10). The rows and retrieval days (44, 47, 49, 50) match frame Seams. The retrieval rows for days 45, 46, 48, 51 and 52 match the days.csv retrieves column and notes.
- Carried models (system-diagram day 45, network-diagram day 49, cia-triangle day 50 to 52, benefit-risk-chart day 51) match the frame. Anchor shown whole on day 44 and withdrawn before day 46's solo trace.
- Traced keys: map room slots (5 total, 3 full, 2 assigned, 0 free, index job waits); stamp counter cap 17 (16/16 meets, 17/17 then 17/18, first miss 18); parallel music desk (7, 3 full, 3 assigned, 1 left, waveform waits); bottling cap 24 (first miss 25); exits 44, 46, 47 (cap 7, first miss 8) and 48 (caps 6 and 9, target 8, first misses 7 and 10); routes A-C-D and P-R-T-S; randint(21, 26) inclusive; [24, 38]; CIA matches on day 50 and in the retrieval.
- Timing: day 53 is 7 + 10 + 10 + 10 + 6 + 2 = 45, the items fit the note's 38, and the 40-minute version is 35 per scope. Day 54 is 3 + 8 + 18 + 6 + 10 = 45 (40-minute version 3 + 5 + 18 + 4 + 10). Device rotation is 15 devices for 30. Pair split on the end test is 10 minutes each.
- Teacher-judged items have look-fors with meet and miss samples. Paper path is marked "part met without a device" for HS-SYS-HW-30.
- Safety and sensitivity: cords and carrying, board line (low voltage USB, teacher only), toy systems only, no real passwords, health's disclosure steps on days 50 to 52. The transit sources are dated, the agency is not named to students, and no personal travel questions are asked.
- Course-level link: day 63 samples HW-29 and SE-31, and HW-30 is carried unscored (scope).
- APPROACH.md unit-plan fields 2, 5, 6, 8 and 10 are present: tools with day, mark, job and verdict, a TOOL-ASKS link, devices per pair, and a technical staff line.
- Sources: OpenStax 6.2 is CC BY-NC-SA 4.0 and covers processes, memory and printer drivers (fetched). The CSTA 2026 standards are CC BY-NC-SA 4.0, and the Systems and Security section is pp. 75 to 87, consistent with pp. 77 to 83 (fetched). FIPS 199 Appendix A defines the three goals.
- No DEFAULTS.md exists for the course, and the plan makes no false "defaults or lens missing" claim.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:computer-science-grade-9:5": {"docs/courses/computer-science-grade-9/s05.md": "5e572b187518118a"}} -->
