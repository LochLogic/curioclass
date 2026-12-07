STATUS: PASS
Line: unit science-grade-8 01 (trusted final read)

Read docs/courses/science-grade-8/s01.md in full, cold. I judged it against the frame (unit 1 row, seams, models, safety, course-level check 1), the scope and sequence (unit 1 section, the band reservations for days 1 to 26, the materials estimate and the shorter path), the days.csv rows for days 1 to 26, and the progression rows s8-collision-forces, s8-forces-motion-mass, s8-kinetic-energy-graphs, s8-design-evaluate and s8-design-test-combine. Day span, sections, kinds, codes, assessed days, readiness (day 1), reteach (day 2), mid-unit (day 17), end (day 25), response and outgoing readiness (day 26) all match. The day 1, 2, 17, 25 and 26 minutes and every point total add up. Every kinetic-energy table (M3, E3, K13, response card E) is correct for half mass times speed squared, and F10 is physically consistent. The design library, the medians, the constraint screen and the E4 and E5 samples agree with each other. The read found three FIRM faults. The three-dimension table gave a crosscutting concept for MS-ETS1-2 and MS-ETS1-3 that the data file does not hold and the scope marks "none attached". The goal map had students test friction on a ramp on day 15, which days.csv and field 8 make a no-kit day with no safety controls. Field 8 left out the frame's control that faces and hands stay outside the cleared lane during collisions. As found: FAIL. All three are fixed in s01.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:21-22 | FIRM | claim not supported by source / contradicts scope | The heading says the table comes from data/standards/ngss-pe-dimensions.csv, and the CCC column read "Structure and Function: Analyze how material properties...". The data file has no crosscutting concept for MS-ETS1-2 or MS-ETS1-3, and the scope reads "none attached". | Both CCC cells now read "None attached in the standard (Curio Class emphasis, frame: structure and function of cushion materials)." (done) |
| s01.md:231 | FIRM | contradicts days.csv and field 8 (safety) | The day 15 practice shape was "tests friction on a ramp", a hands-on ramp activity. days.csv day 15 gives printed evidence (no-kit) and safety "none", and field 8 does not list day 15 as a hands-on day. | Changed to "reads supplied friction records from a ramp". (done) |
| s01.md:280-281 | FIRM | safety control missing (frame, days.csv) | The frame and days.csv require "faces and hands outside the cleared low-energy lane" for every collision. Field 8 said only "faces and hands stay clear of springs" (row 1) and nothing on this (row 2). | Row 1 now adds "and outside the cleared lane during every collision". Row 2 now adds "faces and hands stay outside the cleared lane during every collision". (done) |
| s01.md:86, 89, 111, 124, 125, 128, 148, 151, 160, 166, 180 | SOFT | spelling | British "metres" and "centimetres" in scoring samples, graph labels and cards; the house rule is US spelling. | Replace with "meters" and "centimeters" throughout. |
| s01.md:204 | SOFT | exit shape | The day 6 exit has three asks (record the changes; which was not seen; how to record it). The plan's own header allows at most two parts. | Drop "Record each object's changes in motion and shape;" and keep the unseen-change ask and the record ask. |
| s01.md:26 | SOFT | model order | System-model "begins on day 1" and stability-change "on day 9", before their source rows are retrieved (s7-body-systems-food on day 3, s7-ecosystem-disruption on day 16). | Start the system model on day 3 after retrieval, or move the stability-change retrieval prompt to day 9. |
| s01.md:274 | SOFT | layer above wording | The days.csv goal for day 26 is "Revise the design from end-of-unit evidence for 40 minutes". The plan spends the 40 minutes on four error-group cards, and only one of them (G, H, I) is design work. | Name the design revision inside the 40 minutes (for example, every learner revises E5 from feedback while the cards run). |
| s01.md:13 | SOFT | wording | "outcomes; Record" has a capital after a semicolon. | Change to "outcomes; record". |
| s01.md:21-22 | SOFT | layout | Two orphan table rows with no header row, for two of the five codes. Units 2 to 6 carry no such table (the facts link supplies it). | Add the header row or remove the two rows. |

Counts: 3 FIRM, 6 SOFT.

For the layer above: none
For the layers below:
- The day 15 section/day page must use supplied ramp-friction records, not a student ramp test, unless days.csv adds kit and safety for that day.
- Day plans for days 20 to 24 must print the field 5 design library cards (P20) before day 20.

Checked:
- Header facts, sections, kinds, codes and assessed days against days.csv; unitplan.py check.
- Readiness rows and their grades against the frame seams and the scope table; day 1 and day 2 minute arithmetic.
- Retrieval rows on days 3, 13 and 16 against days.csv notes.
- Every item (M1 to M3, E1 to E5, exits, response cards): one code each, a new case, answer correctness, kinetic-energy arithmetic, medians and constraint screens, point totals (50, of which 40 transfer) and minutes (40 + 10).
- Storyline: phone anchor, question board day 4, model revisions, design problem, consensus model on day 24, unseen trolley transfer on day 25.
- Safety against the frame and days.csv: goggles through cleanup, low-energy horizontal lane, soft stop, teacher-cut cardboard, no eggs or devices, no laser, concussion handling.
- Materials against the scope estimate ($357; $28.50); simulation listed; family note.
- Sources named in field 10 (as cited; not re-fetched).

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s01.md:21-22: CCC cells for MS-ETS1-2 and MS-ETS1-3 now say none is attached in the standard, with the frame's emphasis named as Curio Class's.
2. s01.md:231: day 15 practice shape now reads supplied ramp-friction records.
3. s01.md:280-281: field 8 now keeps faces and hands outside the cleared lane during every collision, in both hands-on rows.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-8:1": {"docs/courses/science-grade-8/s01.md": "e14e588ff42967c6"}} -->
