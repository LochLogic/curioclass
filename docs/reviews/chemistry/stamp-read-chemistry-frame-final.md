STATUS: PASS
Line: frame chemistry (trusted final read)

I read docs/courses/chemistry/frame.md in full against its frames.csv and course-list.csv rows, all 20 grade 10 rows of data/progressions/science.csv (with the grade 6 to 9 and Physics rows they assume or hand to), the science lens, the science rubric, AGENTS.md "Reads and stamps" and DEFAULTS.md. Day, week and unit arithmetic, row placement, standards, hand-offs and the assumes chain all hold, and I found no hard fault, so the frame passes with seven soft notes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/chemistry/frame.md:11 | SOFT | leftover wording | "follow each unit's limits on hot tap water, teacher-handled kettles and hot plates" refers to kettles and hot plates, but no unit allows them now, and Unit 5 bans both. | Replace with "follow each unit's limits on warm tap water; no unit uses a kettle or hot plate." |
| docs/courses/chemistry/frame.md:121 | SOFT | safety clarity | The Unit 6 anchor says "hot water", and its hazards cell says "tap-water comparison" but gives no temperature cap. Unit 5 states its own cap (at or below 40 °C). | In the Unit 6 hazards cell add "warm tap water measured by the teacher, at or below 40 °C" and change the anchor's "hot water" to "warm water". |
| docs/courses/chemistry/frame.md:122 | SOFT | drift from row | Unit 7 judges the device on "criteria such as renewable energy and cost". The row (chem-energy-device-design) and the clarification statement name renewable energy and efficiency. | Change "renewable energy and cost" to "renewable energy, efficiency and cost". |
| docs/courses/chemistry/frame.md:124 | SOFT | completeness | For HS-ESS2-4, the row lists ocean circulation at both the 1 to 10 year scale and the decades-to-centuries scale, and it asks students to tell floating sea-ice area apart from land-glacier volume and its effect on sea level. The unit cell names ocean circulation only at the yearly scale and never states the area-versus-volume distinction, although the anchor is sea-ice extent. | Change "(human activity, solar output)" to "(human activity, ocean circulation, solar output)" and add "Sea-ice extent is kept distinct from land-glacier volume and its effect on sea level." |
| docs/courses/chemistry/frame.md:118 | SOFT | element wording | The Unit 3 "Check set adds" cell labels "structure and properties of water determine how it shapes Earth's surface" as a crosscutting element. That is content, not an appendix G element. | Use the appendix G structure and function element (functions and properties of natural and designed systems can be inferred from their overall structure and the way their components are shaped and used), and keep the water sentence as its application. |
| docs/courses/chemistry/frame.md:13 (and :123) | SOFT | promise not carried | Line 13 places a nature of science item in Unit 8 ("an idea about the atom overturned by evidence"), but Unit 8's "What students learn" cell names no historical model or overturning evidence. Only the check-set cell names the element. | In the Unit 8 "What students learn" cell, name the historical case (for example, the evidence that showed the atom has a small, dense nucleus). |
| docs/courses/chemistry/frame.md:21-82 | SOFT | seams (frame.py note) | Seams does not name the hand-offs to the elective rows (env-* and ess-*) that the grade 10 rows list in `hands_on`. `frame.py check` reports this as a note, not a failure. | Add a short "Handed on to electives" list under Seams, or a sentence saying the elective hand-offs live in the progression rows. |

Counts: 0 FIRM, 7 SOFT.

For the layer above: none.

Checked:
- frames.csv: 11 units, 160 days, 50 minutes, 5 a week, 32 weeks, matching frame lines 7 and 8. The unit days add up: 16+15+10+12+18+13+12+10+18+13+12 = 149. Check and respond days are 3+3+5 = 11, for 160 in total (line 138). `frame.py check` returns 0 failures for chemistry, plus notes.
- Day positions: units run 1-16, 17-31, 32-41, 42-53, then checks 54-56, unit 57-74, 75-87, 88-99, checks 100-102, units 103-112, 113-130, 131-143, 144-155, and checks 156-160. Every readiness day (16, 31, 41, 56, 87, 112, 130, 143) is the last day of the unit before or an intervening respond day. The repair days (33, 45, 58, 89, 114, 115, 136) fall inside the receiving units. Every unit's week range matches days ÷ 5.
- Row placement: each of the 20 chem-* rows appears in exactly one unit, and no other grade's row is claimed as owned. The standards are HS-PS1-1 to 8, HS-PS2-6, HS-PS3-1, 3 and 4, HS-ETS1-2, HS-ESS2-2, 4, 5 and 6, and HS-ESS3-1, 2, 5 and 6, which is 21 expectations, matching line 9.
- The assumes chain: no grade 10 row assumes another grade 10 row, so the unit order is free. Every assumed row of grade 6 to 9 is listed in Seams with the same treatment its row gives, including the last-use grades. All 12 Physics hand-offs match Physics rows that assume the Chemistry row.
- Models table against each row's model_in and model_out: first use and reuse are correct for all 19 models.
- C3 practices and crosscutting concepts against each owned expectation: all match.
- Boundaries against the assessment boundaries (HS-PS1-3 Raoult, PS1-4 bond calculations, PS1-6 equilibrium constants, PS1-7, PS1-8 alpha, beta and gamma, PS3-4 provided materials, ESS3-5 one example, ESS3-6 no running of models): all respected.
- Facts: alkali metal trend, the neon contrast, the iron hand warmer (releases energy) and baking soda with vinegar (absorbs it), the urea and sodium acetate packs as physical changes, the slack bag for mass, the Haber process, a fuel pellet against a tonne of coal, carbon uptake by ocean and land, the delta cases, and the 38% arithmetic ((7.05 - 4.35) / 7.05 = 0.383).
- Cross-subject week logic (later, concurrent or taught before) against the frame's own stated weeks.

Not checked: scope and sequence, days.csv, unit plans, days. I did not check the 4.35 million km² value for September 2024 against the NSIDC file, because the network fetch failed; I checked only the arithmetic. I did not open the Physics, Geometry, ELA or World History frames for their unit numbers or weeks.
<!-- read-hashes {"frame:chemistry": {"docs/courses/chemistry/frame.md": "44c5437e944e891e"}} -->
