STATUS: PASS
Line: unit science-grade-4 02 (trusted final read)

I read docs/courses/science-grade-4/s02.md in full, cold. I checked it against the frame's unit 2 row, seams, safety, budget and cross-subject bridges, the scope's unit 2 section and materials table, the days.csv rows for days 16 to 38, the progression rows s4-energy-transfer, s4-energy-device, s4-energy-resources, sk-sun-warms, s3-design-problem and s3-environment-change-solution, and the grade 1 days.csv for the sunlight handoff. I fetched three EIA pages (hydropower, hydropower and the environment, wind and the environment) and confirmed the section headings and sentences that the items print. As found there were two FIRMs. First, the U6 day 23 row gave the kind as Fluency, but days.csv and the plan's own header say Application. Second, field 4 said grade 1 day 42 carries the sun-as-light-source retrieval, but the frame, the scope and the grade 1 days.csv all put it on day 38. I fixed both. Item arithmetic checks out: 8 + 6 + 4 + 10 = 28 points, the day 36 and day 37 budgets each total 45, and every E-exit key is correct (the switch, generator and budget cases, and the tied bar graph).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:261 | FIRM | contradicts days.csv | The U6 day 23 kind was "Fluency"; days.csv and field 1 both say Application. | Change it to "Application". Done. |
| s02.md:40 | FIRM | wrong fact, contradicts frame and scope | "The ledger's grade 1 day 42 concerns light sources." The grade 1 retrieval of sk-sun-warms is on day 38. | Replace with "Grade 1 day 38 retrieves the sun only as a light source, not warming". Done. |
| s02.md:259-260 | SOFT | minutes | With one circuit set, days 21 and 22 give 15 minutes of turns for ten children at 90 seconds each, which leaves no time for resets. The frame names five minutes of setup and resets. | Name the 5-minute opening on each of days 20 to 22 as setup and reset time. |
| s02.md:142 | SOFT | budget | The plan's allowance ($8 crank, $5 consumables, $30 in total) differs from the scope's provisional $28 ($10 crank, $1 foil). It stays within the ceiling. | Align the figures or state the reason. |
| s02.md:142, 150 | SOFT | stock | Day 18 uses an acrylic mirror and counts it as stock, but the scope buys the mirrors in unit 6. | Pull unit 6's mirror purchase forward, or list the mirror as a unit 2 item. |
| s02.md:60 | SOFT | realistic result | A palm-warmed spoon touched briefly to a cooler spoon will probably raise it less than 1 degree. The plan's fallback (a dated reading, record-based points) covers this. | Keep the fallback. Consider a longer contact time in the pretest. |
| s02.md:272 | SOFT | frame detail | The frame's ten-tile natural-gas comparison ("each tile one tenth of the state's generation") is only implied by "ordered picture graph". | Name the ten-tile shading on day 34. |
| s02.md:218 | SOFT | exit gives away | E24's stem ("tested only beside the box") points straight at the missing test. | Leave where the plans were tested unstated. |

Counts: 2 FIRM, 6 SOFT.

For the layer above: The scope's unit 2 paragraph says day 36 uses "six groups of five ... four five-minute observation stations". The days.csv day 36 note, which the plan follows, has four consecutive whole-class adult demonstrations instead. Suggested scope change: replace "six groups of five use four five-minute observation stations and two five-minute independent device/portfolio tasks" with "four consecutive five-minute adult demonstrations, each seen in two seated waves of fifteen, then five minutes for the generator record and five to locate portfolio evidence".
For the layers below: none

Checked:
- Span, sections, kinds, codes and goals against days.csv; each U6 row adds to 45.
- Readiness on day 15 with the response inside day 18; retrievals on days 16, 18, 24 and 30.
- Split ends on days 36 and 37, scored once after day 38; the portfolio reused without recollection.
- Safety controls against the frame and progression: drums and rice, sunlight, circuits, the optional car and the optional heater.
- Sensitivity notes on days 32 and 34; the math and ELA bridges on days 24, 31 and 34.
- EIA source headings, fetched. Exit and item keys.
- unitplan.py check.

Not checked: section plans, days, items. The Colorado 2024 share rounding was not re-fetched.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s02.md U6 day 23 kind changed from Fluency to Application.
2. s02.md field 4: "The ledger's grade 1 day 42 concerns light sources" became "Grade 1 day 38 retrieves the sun only as a light source, not warming".
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-4:2": {"docs/courses/science-grade-4/s02.md": "6107102f7b47ae9e"}} -->
