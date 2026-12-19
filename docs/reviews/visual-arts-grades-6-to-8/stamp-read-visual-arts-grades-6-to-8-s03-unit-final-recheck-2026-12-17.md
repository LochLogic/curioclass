STATUS: PASS
Line: unit visual-arts-grades-6-to-8 03 (trusted final re-check of the fixed text)

The first reader named specific works: NMAI snow goggles 23/5639 (probably Inupiaq, Alaska, 1880 to 1900, ivory); the Berkeley curb cut told from UC Berkeley's history project and Patrick William Connally's words; and Sher-Gil's *Group of Three Girls* on the NGMA's Google Arts and Culture page. The reader also added the day 41 look-describe-interpret retrieval row (days.csv retrieves va-g6-look), removed "sturdy/cleanly" from the Cr2.3 look-for so it no longer judges neatness, tied the baseline and check to the main look-for (each need met by a part of the model), and added a by-day safe-use line. The facts verify, and the changes agree with days.csv. Verdict: PASS, no FIRM.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/visual-arts-grades-6-to-8/s03.md:20 | SOFT | The chosen goggles are ivory, but day 35's goal (days.csv) and the frame say "carved wood or bone". The frame lets the plan pick the object, so this is not a contradiction, but the day text will read slightly off. | none in the plan; the layer above could read "carved wood, bone or ivory" |
| docs/courses/visual-arts-grades-6-to-8/s03.md:21 | SOFT | The frame says the curb cut is told "from a public agency's or museum's page", and the sensitivity read names "the agency's page". The plan uses a UC Berkeley history project (a public university), with no city page. | add a City of Berkeley page if one exists, or leave as is |
| docs/courses/visual-arts-grades-6-to-8/s03.md:99 | SOFT | The by-day safe use skips day 48 (respond: "a need met in the model", which means scissors and cardboard again). | add "day 48 as days 42 to 45" |
| docs/courses/visual-arts-grades-6-to-8/s03.md:111 | SOFT | The Inuit organization's or maker's words, which the frame asks the sensitivity agent to read first, are still listed as to make. | carry to the sensitivity read (already listed) |

Counts: 0 FIRM, 4 SOFT.
For the layer above: day 35 and the frame say "carved wood or bone". The picked NMAI object is ivory.
For the layers below: none
Checked:
- NMAI_250892 / 23/5639: Snow goggles, probably Inupiaq, Alaska, 1880-1900, ivory and hide thong/babiche.
- Berkeley: the summer 1972 curb ramp survey/plan, the February 1973 council resolution, the Rolling Quads, and the adoption of Hale Zukas's ramp design (revolution.berkeley.edu); Connally is quoted on the first-curb-ramps page.
- Sher-Gil: Google Arts and Culture wwH6P_d83npQIg, *Group of Three Girls*, 1935, NGMA New Delhi.
- The day 41 retrieval, the day 39 baseline look-for and the day 47 items agree with days.csv.
Fixed and re-checked: none. unitplan.py check: 0 failures (s03 PASS).

<!-- read-hashes {"unit:visual-arts-grades-6-to-8:3": {"docs/courses/visual-arts-grades-6-to-8/s03.md": "f1d7b20d03b01851"}} -->
