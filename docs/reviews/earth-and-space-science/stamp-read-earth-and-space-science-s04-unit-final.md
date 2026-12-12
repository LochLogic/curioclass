STATUS: PASS
Line: unit earth-and-space-science 04

I read docs/courses/earth-and-space-science/s04.md in full, along with its facts from plan_facts.py. I checked it against the frame's unit 4 row, its seams, cross-subject and safety lines; the scope and sequence's unit 4 section, earlier-grade table and course-level checks; the days.csv rows for days 54 to 71 (tools, supplies and safety included); and the progression rows ess-streams-floods and ess-groundwater, plus one hop to the rows they assume. Verdict as found: no FIRM. The day list matches days.csv word for word on all 17 rows. Sections, kinds, codes, the readiness check on day 54 with its reteach on day 56, the end test on day 70 and the respond day 71 all agree with the layers above. Every computed key is right, every part fits its minutes, and the safety controls cover the days.csv wording. The plan reads PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/earth-and-space-science/s04.md:62 | SOFT | wording | The day 66 retrieval row sits under "The row and task (days.csv)", but its cell is the beside-course note, not a retrieval row. The actual retrieval is a recall of day 56 within the unit. | Change the cell to "Recall of the day 56 cycle (s6-water-cycle-energy, checked on day 54)". |
| docs/courses/earth-and-space-science/s04.md:161 | SOFT | time | Each day 71 round is 4 + 8 = 12 minutes, but "Teach the largest gap" has no minutes of its own. | Write "While pairs use worked contrasts for 4 minutes, teach the largest gap at one table." |
| docs/courses/earth-and-space-science/s04.md:22 | SOFT | field (APPROACH field 2) | The outcome table names the practice and the idea, and implies the crosscutting concept only in "Connection and limit". The three dimensions are not named at element level per outcome. | Add each outcome's practice element and crosscutting element by name (for example, CUR-ESS.13: analyzing data; cause and effect). |
| docs/courses/earth-and-space-science/s04.md:18 | SOFT | storyline | The day 64 note says it "answers the question board's first question" (how rare, how much paving added). In the plan, day 64 closes the second group, "What changed uphill?", and the first group, "Why twice?", runs on days 56 to 60. | Name day 64 as answering both "Why twice?" and "What changed uphill?", or reorder the group labels. |
| docs/courses/earth-and-space-science/s04.md:79 | SOFT | supplies | The "established grass" inserts need weeks of lead time and appear in neither the supplies line nor the cost. | Add "grass inserts (sod squares or seeded two weeks ahead), borrowed or under $10" to For thirty. |
| docs/courses/earth-and-space-science/s04.md:169 | SOFT | field 8 | There is no link to a course TOOL-ASKS.md (the course has none yet). "No tool changes requested" stands in for it. | When the file exists, add the link. |

Counts: 0 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none (unitplan.py names no section files for unit 4; none exist yet)

Checked:
- Day list against days.csv on all 17 rows (kind, goal, codes, note): exact. Header span, sections and kinds by count also match.
- Readiness: day 54, last 10 minutes (1 + 3 × 3 = 10). The three rows match the frame seams and the scope table, and the day 56 reteach fits 4 + 30 + 12 + 4 = 50. "Many" is more than 10 of 30.
- Retrieval rows: days 57, 58, 60, 62 and 68 match the days.csv notes and the cross-subject table. The day 62 key is 0.49 and its complement 0.51.
- End test: 3 + 45 + 2 = 50 minutes, with 15 minutes per code as days.csv asks. All keys recomputed: 9 m³/s from both the product and the rating; 1 h lag; T = 5 and 10; 48.8%; +19 m³/s and −55 min; 43% and 32%; flow east; 8 m drawdown; Q = 4 m³/day. Each item has look-fors and sample answers, owner sections are correct, and the stream-table graph is used unscored as the frame asks.
- Anchor arithmetic: increases 250, 600 and 2,840; design differences 704, 267 and 673. Invented backups: 0.15 m³/s; lag 0 and 30 s; porosities 37%, 30% and 47%.
- Minutes: day 59 = 50, day 61 = 50, day 65 = 50, day 71 = 2 + 36 + 2 + 10 = 50. Handwashing: 30 / 3 × 45 s = 7.5 min.
- Safety controls cover the days.csv wording for days 59, 61 and 65 and the frame's clean-up minutes. Sensitivity is handled on days 55 and 64.
- Cost of $135 matches the frame. Cross-course boundaries hold: no contaminant transport and no stormwater design.
- NWS 2016 page checked: gauge rainfall from 5 minutes to 3 hours is at a 1/1000 annual exceedance probability or less, as the plan states. The USGS fact sheet would not load, so the 3-hour totals and tributary peaks are taken from the named source.
- `unitplan.py check`: PASS on s04.md.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:earth-and-space-science:4": {"docs/courses/earth-and-space-science/s04.md": "5364532e655d45da"}} -->
