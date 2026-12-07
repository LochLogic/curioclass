STATUS: PASS
Line: frame computer-science-grade-7 (trusted final read)

I read docs/courses/computer-science-grade-7/frame.md in full and judged it against its rows in frames.csv and course-list.csv, the 19 grade 7 rows of data/progressions/computer-science.csv, the grade 6 rows they assume, the grade 8 rows that pick them up, the computer science STANDARD.md (sections 2 and 3, "Ownership", ordering constraints) and the CSTA 2026 statements. The frame agrees with frames.csv (6 units, 64 days, 45 minutes, 2 a week, 32 weeks, year). Every owned row is placed once, the 15 owned ids are right and fit the content, no `~` id is claimed, every seam and handoff matches the rows at both ends, and the dates, sources and facts I checked hold. The read found one FIRM: an internal inconsistency in the Day kinds list, which leaves out two sessions that the Units table labels society sessions. It is fixed. The read as found was FAIL. It is PASS after the fix.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-7/frame.md:104-105 | FIRM | internal consistency | Day kinds defines Application as "a make, design or society session" and then lists the Application sessions. The list leaves out unit 5 session 50 and unit 6 session 58, which the Units table labels "(society)", so those two days have no day kind | "unit 5 sessions 48, 51 and 52, unit 6 session 61)" changed to "unit 5 sessions 48, 50, 51 and 52, unit 6 sessions 58 and 61)" (done) |
| docs/courses/computer-science-grade-7/frame.md:266 | SOFT | precision | Unit 3 Out points "conclusions about a population from a sample" to "grade 8's MS-DAT-DI-25", but DI-25 covers relationships among variables and classification or prediction, not sampling | Drop "; grade 8's MS-DAT-DI-25" and keep "math grade 7 unit 8" |
| docs/courses/computer-science-grade-7/frame.md:12-34 | SOFT | readability | The Days bullet is one 23-line paragraph that mixes the arithmetic, load reasons and the C1 count | Split the load reasons and the C1 count into their own sentences or bullets |
| docs/courses/computer-science-grade-7/frame.md:304 | SOFT | stale note | For the lead 1 says "Unit 6 now runs course days 55 to 61 (one day earlier)". This is change history, not the current state | Drop "now" and "(one day earlier)" |
| docs/courses/computer-science-grade-7/frame.md:203 | SOFT | precision | The seam row joins g6-compare-systems and g6-devices-industry to both g7-access-differences and g7-system-requirements, but g7-system-requirements assumes only g6-compare-systems | Name the pairing in the "Row here" cell, for example "g7-access-differences (both); g7-system-requirements (g6-compare-systems)" |
| docs/courses/computer-science-grade-7/frame.md:269 | SOFT | sourcing | The unit 6 anchor's first date waits on a museum or government source "before use". This is correctly deferred, but no date is named yet | The scope and sequence names the date and its source |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below:
- The scope and sequence should treat sessions 50 and 58 as Application (society) days, matching the corrected Day kinds list.

Checked:
- frames.csv row 19: 6 units, 64 days, 45 to 45 minutes, 2 a week, 32 weeks, year. course-list `grade:7`, active.
- Unit days add up: 10+12+8+10+11+7 = 58, plus 4 check days and 2 respond days = 64. Teaching days add up: 8+10+8+8+9+7 = 50.
- Unit ranges: 1-10, 11-22, 23-30, check 31-32, respond 33, 34-43, 44-54, 55-61, check 62-63, respond 64. Every session number falls in its unit. End-of-unit days 9, 21, 42 and 53 and respond days 10, 22, 43 and 54 are right.
- Weeks follow the ceil(n/2) rule: unit 2 in weeks 6-11, unit 6 in weeks 28-31, checks in week 16 and in weeks 31 and 32. School days 78, 80, 83, 155, 158 and 160 match data/plans/calendar.csv.
- The grade 7 core check days listed (45, 57-58, 63-64, 67, 109-110, 116-117, 119, year-end in week 32) match calendar.csv.
- Device days: 3+8+2+3+1 = 17 of 50, and every unit has an unplugged session.
- Lists days outside the standards: 3 of 50 is 6 percent, under the 10 percent limit (5 days), so about 2 days of room. 64/19 is about 3.4 sessions a row.
- Check minutes fit in 45: day 31 is 18+15, day 32 is 10+12, day 62 is 12+11+12 and day 63 is 10+10+10.
- All 19 grade 7 rows are placed once (2/4/3/3/4/3). The 15 owned ids match the rows, and the 5 `~` ids are named as used again and not claimed. CSTA statement verbs fit the look-fors. DI-26 does not require a tool.
- STANDARD.md ordering holds: VD-16 and PD-12 come before RD-17 and PS-01, ML-06 and DC-21 to 24 come before ML-07, and NT-34 comes before NT-35 (all grade 6).
- All 18 assumed grade 6 rows appear in Seams with the right grade 6 units (checked against grade 6's Handed on table), and each retrieval session named carries that retrieval.
- All 18 grade 8 rows that assume grade 7 rows are in Handed on with the right grade 8 units (checked against grade 8's Picked up table).
- Cross-subject unit days and weeks match calendar.csv: math unit 2 (13-33, weeks 3-7), math unit 8 (139-157, weeks 28-32), science unit 2 (24-41, weeks 5-9). The cited codes 7.RP.A.2a, 7.SP.C.5, 7.SP.A.1 and MS-ETS1-4 are right.
- Facts:
  - NISTIR 8280 is dated December 2019.
  - Koenecke and others, PNAS, 2020: the speech recognition error rate for Black speakers is nearly double that for white speakers.
  - The OPM breach was in 2015, with the House Oversight report in 2016.
  - The FCC voted 2-1 on 2025-09-30 to end E-Rate support for hotspot lending and school bus Wi-Fi (fcc.gov, ala.org).
  - The archived Year 8 "Layers of computing systems" unit has lesson 5 "Thinking machines" (raspberrypi.org/curriculum/archived/key-stage-3/computing-systems).
  - OGL v3.0, Oak National Academy, and telephone operators being mostly women all hold.
- Safety and privacy lines hold: no student accounts, invented data only, no live generated-text tool, yarn kept on tables, the health "If a student tells you something" steps, paper paths, and the part-met marks for PD-13 and ML-07 that match the rows' notes.
- `python -X utf8 scripts/frame.py check`: computer-science-grade-7 has 0 failures (notes: 64 days; 1 Pending marker for BASE-TEXTS teach-computing-curriculum).

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. FIRM, Day kinds (frame.md lines 104-105): the Application list now reads "(unit 1 sessions 7 and 8, unit 2 sessions 17 to 20, unit 3 sessions 25, 29 and 30, unit 4 sessions 38 and 41, unit 5 sessions 48, 50, 51 and 52, unit 6 sessions 58 and 61)".
`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:computer-science-grade-7": {"docs/courses/computer-science-grade-7/frame.md": "d8264c7a9cac3dee"}} -->
