STATUS: PASS
Line: unit computer-science-grade-11 03

I read docs/courses/computer-science-grade-11/s03.md in full with its facts from plan_facts.py, along with the layers above it: the frame's unit 3 row, Seams, Models carried, Devices, Safety, Costs and the mid-year check row; the scope's unit 3 section, the mid-year check section and the Shorter path; days.csv days 22 to 35; and the progression rows g11-multivariate-viz, g11-evaluate-simulation, g10-visual-data and g10-clean-text. Judged against those layers, the unit plan holds. The day span is 23 to 32, with 3.1 on days 23 to 28 and 3.2 on days 29 to 32. Kinds are 4 understanding, 2 fluency and 4 application, all matching days.csv. The readiness check is given on day 22 to every student, and the worked examples sit where the Seams table and days.csv put them (B on day 23, A on day 24). The mid-year check stands for the unit, as the frame sets. Day 33 is a 40-minute sitting with 35 task minutes (25 on chart and simulation, 10 on the caption), and the revised chart is scored outside the sitting. The Specialty I day, the device days, the safety lines and the $6 cost all match. Hill Station is the frame's approved fallback and is marked "invented for practice". I traced every data value and key and found them correct: the heavy-rain table gives April (0,1), June (1,1), July (2,1), August (1,0) and September (0,1). On the parcel chart, Oak is 3 squares and Pine 2 above the cut at 87, so "half again as tall" is right. The readiness kite chart and every retrieval prompt key correctly. All minute sums I checked add to 45. No FIRM found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-11/s03.md:171 | SOFT | tool link | Field 8 links the two planned pages to scope-and-sequence.md#for-the-lead, not to the course's TOOL-ASKS.md as UNIT-PLAN rule 10 and APPROACH field 8 ask. The file does not exist yet. | Once docs/courses/computer-science-grade-11/TOOL-ASKS.md exists, change the link target to `TOOL-ASKS.md`. |
| docs/courses/computer-science-grade-11/s03.md:110 | SOFT | one ask | Item 1b stacks several asks: trace, judge, recommend, assumption, limit, and "Who could be misled?". The frame's three-part judgment explains most of them, but the last question adds a further ask. | Drop "Who could be misled?" from the prompt and keep the affected reader in the look-for. |
| docs/courses/computer-science-grade-11/s03.md:20 | SOFT | APPROACH field 2 | Practices are named by code only (CT8, IC4, IC3, ESR1). APPROACH field 2 asks for code and our label. | Write "(CT8, build and plan)", "(IC4, run a project)", "(IC3, explain and give feedback)" and "(ESR1, weigh who gains and who is harmed)". |
| docs/courses/computer-science-grade-11/s03.md:49 | SOFT | wording | "give ten minutes each inside the opening" clashes with the three-minute opening. The arithmetic (3 + 5 + 2) shows the repair runs past the opening. | "give ten minutes each: the three-minute opening and the next seven". |
| docs/courses/computer-science-grade-11/s03.md:55 | SOFT | wording | The day 23 retrieval says "by yesterday's rules". Day 22 is school day 54 and day 23 is school day 57, so day 22 was not yesterday. | "by day 22's rules". |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none
For the layers below: no section plans (u03-*.md) exist yet. unitplan.py printed no section-file lines. When TOOL-ASKS.md is written, it needs headings for the no-code chart page and the crosswalk simulation page (frame For the lead 4).

Checked:
- Header, sections, day span, school days, weeks and kinds against days.csv. The day list matches days.csv (gate PASS).
- Field 2: each standard's parts in our own words, limits, the anchor shown whole (day 23), withdrawn (before day 26, then day 28), first built alone (day 26), and six unplugged days counted, which matches days.csv.
- Field 3: builds on, leads to and returns (unit 4 days 37 and 44, unit 5 day 51, g12-capstone-build) match the frame and progression.
- Field 4: given on day 22 to every student, items keyed, repairs on days 23 and 24 as the Seams table and days.csv set. The retrieval rows match days.csv `retrieves`.
- Field 5: P drafted on day 26, given written feedback, revised on day 28 and scored after day 33. Day 33 holds items 1a, 1b, 2 and 3 with look-fors and two samples each. Every item comes after its teaching, and all are new cases except item 3, which the frame sets as the student's own caption. All data and keys traced.
- Goal map: verbs, exit kinds and practice shapes match.
- Error register: one mistake per letter.
- Field 7: marking time and day 35 minutes (45), with unit 4's readiness in the last ten minutes.
- Field 8: device days 25, 26, 28 and 29, the four room paths, the paper path, part met without a device for HS-DAT-DI-25 only, $6, the technical-staff line, and the safety line on the security retrievals.
- Shorter-year folds match the scope.
- Field 9 family note.
- Field 10 sources: NOAA overview opened, extract unavailable, fallback marked.
- US spelling, no em dashes, no company names.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:computer-science-grade-11:3": {"docs/courses/computer-science-grade-11/s03.md": "bf502ea23914985a"}} -->
