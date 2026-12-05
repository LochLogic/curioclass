STATUS: PASS
Line: ss science-grade-8 (trusted final read)

Read cold in full: docs/courses/science-grade-8/scope-and-sequence.md and data/plans/science-grade-8/days.csv (160 rows), against frame.md, the course's frames.csv and course-list.csv rows, the 26 grade 8 rows of data/progressions/science.csv, the context files, and math 8 and ELA 8 days.csv for the same-year bridge claims. The scope matches the frame on unit order, names, spans, counts, minutes, readiness, reteach, mid, end, course check and respond days. Every owned row is taught before it is assessed. The read found six FIRM faults: three places where the scope contradicted days.csv or itself, and three safety controls in days.csv that were weaker than the frame and progression. All six are fixed in the scope's home. The read now passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:5 | FIRM | scope vs days.csv | Says unit 4 has one section, 4.1, and the other units keep `n.1` placeholders. days.csv uses sections 1.1 to 1.5, 2.1 to 2.4, 3.1 to 3.6, 4.1 to 4.6, 5.1 to 5.5 and 6.1 to 6.6 | Replaced with "its `unit` column places the days in sections: five in unit 1, four in unit 2, six in unit 3, six in unit 4, five in unit 5 and six in unit 6." |
| scope-and-sequence.md:27 | FIRM | scope vs days.csv | "seven Understanding days, one Fluency day". days.csv unit 2 has 8 Understanding days, 0 Fluency, 10 Application, 1 Check and 1 Respond | Changed to "eight Understanding days, ten Application days, one Check day and one Respond day" |
| scope-and-sequence.md:262 | FIRM | scope vs itself and days.csv | Unit 5 row says "end assessment/response 85; unit 6 readiness 15". Day 131 is 40 response minutes plus 10 readiness minutes (day note and scope lines 63 and 266), so the split is 50+25+15 = 90 and 10 | Changed to "end assessment/response 90; unit 6 readiness 10" (total is still 250) |
| days.csv days 5, 6, 8, 9, 10, 13, 14, 20 to 24; scope-and-sequence.md:17 and :277 | FIRM | safety vs frame and progression | Drop and collision control was only "eye protection". The frame and s8-collision-forces require impact-rated goggles for everyone in the test area through cleanup, with faces and hands outside the cleared low-energy lane. The scope budgeted "splash goggles" | days.csv safety: "drops and collisions: impact-rated goggles for everyone in the test area through cleanup, faces and hands outside the cleared low-energy lane". Scope :17 sentence rewritten to match. Scope :277 now reads "31 impact-rated splash goggles" |
| days.csv days 63 to 65 | FIRM | safety vs frame and progression | Goggles were tied only to "moving fragments". The frame (unit 3) and s8-fields say every physical static test uses goggles, away from mouths, outlets and sensitive equipment | "moving fragments: eye protection" changed to "every static test: goggles on, materials away from mouths, outlets and sensitive equipment" |
| days.csv days 83 to 86, 88 to 91 | FIRM | safety vs frame | Lamp model days were missing the frame's unit 4 control "Keep beams below faces" | Appended "; lamp beams: keep below faces" |
| days.csv codes, days 52 to 74 (16 days) | SOFT | code marking | MS-PS3-5 appears plain, but the progression row is ~MS-PS3-5 (applied, owned in grade 6). Every day note and the scope say it is applied and owned in grade 6, and the scope counts 26 owned codes, so nothing claims it as owned. Marking it ~ in days.csv makes the gate fail s03.md days 66 and 73 ("no item for ~MS-PS3-5"), so the change was reverted | Not applied. Mark ~MS-PS3-5 in days.csv and the s03 items together in one later pass |
| scope-and-sequence.md:142 to 167 vs days.csv | SOFT | tag drift | Teaching-day lists leave out some tagged days: s8-solar-system-scale on days 78 and 96, s8-genes-proteins-traits on 116, s8-cell-parts-function on 116, s8-fossil-record, s8-natural-selection and s8-selection-math on 144. MS-LS1-4 is coded on days 123 and 124 with no s8-reproduction-behaviors skill (the frame places its beginning in unit 5) | Accepted |
| days.csv days 26, 46, 78, 104, 106, 131, 133 | SOFT | consistency | Readiness and reteach rows are named in notes, not the skills cell, while days 1 and 76 list them in skills. Day 78's skill is s8-solar-system-scale, not the two rows it reteaches | Accepted |
| days.csv day 121 | SOFT | wording | The note says "collection 10 min" where the scope says ten response minutes | Accepted |

Counts: 6 FIRM, 4 SOFT.

For the layer above: none that makes the scope impossible. frame.py check prints a note for this course: "Seams does not name ess-mars-water, ess-sky-observation" (frame only, not a failure).
For the layers below: s03.md items on days 66 and 73 should carry ~MS-PS3-5 when days.csv marks it. Unit plans should carry the impact-rated goggle, static-goggle and beams-below-faces controls into the day safety sections.

Checked:
- Unit spans 1-26, 27-46, 47-74, 77-104, 105-131, 132-158; 26+20+28+28+27+27 = 156, plus days 75, 76, 159, 160 = 160. Minutes 1,300, 1,000, 1,400, 1,400, 1,350, 1,350 = 8,000. Weeks are ceil(day/5): 6, 10, 15, 16, 21, 24, 26, 27, 32 all correct.
- days.csv: days 1..160 with no gaps; stretch values match the units; kinds are all valid; leading minute allocations sum to 50 on every day; per-unit base and ours totals (1,075/225, 880/120, 1,050/350, 1,200/200, 1,100/250, 1,165/185) match the frame and the scope table.
- Readiness days 1, 26, 46, 76, 104, 131; reteach days 2, 48, 78, 106, 133 and the unit 2 responses inside days 28 and 32; mid days 17, 66, 97, 121, 143; end days 25, 45, 73, 103, 130, 157; course days 75/76 and 159/160. All match the frame. Every owned row is taught before its mid or end assessment.
- 27 codes on days (26 owned plus applied MS-PS3-5), all in ngss-pes.txt. Last-use grades in the earlier-row table agree with the progression handoff lines. Retrieval and readiness placements are present in the day notes.
- Same-year bridges against math 8 and ELA 8 days.csv: scatter plots 56-69, functions 93-115, integer exponents 118-137, ELA argument 31-62, research 63-88, gene unit from 129.
- Shorter path: 8,000 - 500 = 7,500; 160 x 5 = 800; 8,000 - 150 x 45 = 1,250. Materials rows and totals ($832.00 class, $77.00 one-child) and impressions (days x 30 + 120) all add up.
- Safety cross-check: magnets, coil, speaker, latex-free balloon, book drop, sun viewing, alcohol extraction (day 122) and paper-beak (day 145) controls match the frame and progression, apart from the three fixed above.

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md:5, the section sentence now matches the days.csv unit column.
2. scope-and-sequence.md:27, the unit 2 kind counts now match days.csv.
3. scope-and-sequence.md:262, the unit 5 end/readiness split is now 90/10.
4. days.csv days 5, 6, 8, 9, 10, 13, 14, 20 to 24 safety now has impact-rated goggles through cleanup and faces and hands outside the lane; scope :17 and :277 match.
5. days.csv days 63 to 65 safety now has goggles for every static test, away from mouths, outlets and sensitive equipment.
6. days.csv days 83 to 86 and 88 to 91 safety now has "lamp beams: keep below faces".
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:science-grade-8": {"docs/courses/science-grade-8/scope-and-sequence.md": "1e5c35cb43075399", "data/plans/science-grade-8/days.csv": "577396053d6f1d0a"}} -->
