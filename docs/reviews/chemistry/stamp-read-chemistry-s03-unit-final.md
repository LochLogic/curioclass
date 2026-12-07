STATUS: PASS
Line: unit chemistry 03 (trusted final read)

Read docs/courses/chemistry/s03.md in full, cold. I checked it against frame row 3, scope unit 3 and its cost row, days.csv days 31 to 41 (with supplies and safety), the progression row chem-water-earth-materials, HS-ESS2-5, the rubric, the lens and DEFAULTS. Span, sections, kinds (3/5/1/1), codes, readiness on day 31 with repair on day 33, plate-model retrieval on day 32, assessed day 40 and respond day 41 all agree. The freezing, stream-table and vinegar controls match the frame: flexible plastic with headspace on a catch tray and never glass, towels, teacher-dispensed vinegar at no more than 5 percent in open cups, no heating of rock. The geoscience facts are correct (carbonic acid, gypsum giving calcium and sulfate, open ice structure, flux melting compared with melt viscosity). Every day's minutes add to 50. Points: 20, with 16 transfer points (80 percent). The day 41 notation key is right. Three FIRMs were found. First, the plan left out the rock salt and quartz dissolving comparison: it is set up on day 36 and read on day 37, and the frame, the scope and days.csv all require it. Second, the day list rows for days 34, 36, 37 and 38 were out of date against days.csv. Third, the cost used the scope's old totals ($87 / $11.80 instead of $90 / $12.30). Verdict as found: FAIL; after the fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/chemistry/s03.md:122, 123, 193, 194, 195, 58 | FIRM | contradicts the layers above | The student-planned rock salt and quartz comparison (frame; scope day 36 set-up and day 37 reading; days.csv supplies) was missing. Field 8 had no salt, and day 38 treated salt and quartz only as supplied records. | Done: added the materials and set-up to field 8 day 36, the cups to day 37, a 5-minute set-up on day 36 and the reading on day 37 in U6, "the class rock salt and quartz record" on day 38, and the comparison named in R1. |
| docs/courses/chemistry/s03.md:150, 152, 153, 154 | FIRM | mechanical field differs from data | Day list notes and goals for days 34, 36, 37 and 38 did not match days.csv ("air space" instead of "ample headspace"; rock salt set-up and reading missing). | Done: the four rows were copied exactly from days.csv. |
| docs/courses/chemistry/s03.md:114 | FIRM | cost contradicts scope | Gave the scope allowance as $87 / $11.80. The scope's unit 3 total is $90 / $12.30, which includes rock salt. | Done: $90 / $12.30, provisional totals $120 / $17.30. |
| docs/courses/chemistry/s03.md:43 | SOFT | stray table fragment | A headerless, orphan "earlier rows" line lists only s6-water-cycle-energy. Other units leave this generated block empty. | Delete the line, or regenerate the full table with header and the s6-rock-cycle row. |
| docs/courses/chemistry/s03.md:28 | SOFT | handoff | Returns omit the frame's handoff to Physics (phys-landforms-scales). | Append: "Physics unit 9 sets weathering and erosion against uplift at many scales." |
| docs/courses/chemistry/s03.md:58, 60 | SOFT | transfer evidence | T1 and T2 are unscored, so the scope's "new landscape transfer" on day 40 adds no scored evidence. The scored transfer (R2) receives teacher component notes before scoring. | Score one short T prompt unaided on day 40, or state that R2 is the scored transfer. |
| docs/courses/chemistry/s03.md:58 | SOFT | transfer not new | T1's halite against quartz flow comparison now mirrors the class's own rock salt and quartz investigation. | Swap T1's dissolving case for an unfamiliar soluble mineral (for example gypsum is used in R2; choose another, such as sylvite). |
| docs/courses/chemistry/s03.md:157, 158, 162, 163 | SOFT | one ask | The exits on days 33, 34, 38 and 39 carry (a)/(b) asks. | Keep one ask per exit. |

Counts: 3 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none found (section plans not opened)

Checked:
- Days 31 to 41 against days.csv (the day list now matches the data row for row), with supplies and safety
- Frame row 3 hazards and the no-kit partial-coverage statement; scope unit 3 section, candidate cell, cost row
- Progression row (water properties list, wet and dry melting, light and temperature records); readiness items match s02 day 31
- Minutes for every day, including day 33's repairs and day 39's 10/3/17/5 split; point arithmetic
- Facts and invented data plausibility (light profiles, temperature swings, cave width series, ice volume headroom 150 mL in 250 mL)
- unitplan.py check: PASS on s03.md

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s03.md field 8 (day 36 materials, day 37 materials), U6 days 36, 37 and 38, and field 5 R1: added the student-planned rock salt and quartz dissolving comparison, set up on day 36 and read on day 37.
2. s03.md day list rows 34, 36, 37 and 38: copied exactly from days.csv.
3. s03.md field 8 cost: the scope allowance is corrected to $90 / $12.30 and the provisional totals to $120 / $17.30.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:chemistry:3": {"docs/courses/chemistry/s03.md": "37259ae9cf25c706"}} -->
