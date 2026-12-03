STATUS: PASS
Line: prog science 10
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/science.csv, the 20 grade 10 (Chemistry) rows in full, with the grade 6 to 9 rows they assume and the Physics, Earth and Space, and Environmental rows they hand on to; data/standards/ngss-pes.txt (HS-PS1, HS-PS3 and the HS-ESS lines placed in Chemistry); `progression.py check science` (0 failures); the latest Codex read v100 and the fixes merged since.

Verdict: Chemistry owns HS-PS1-1 to -8, HS-PS2-6, HS-PS3-1, -3, -4, HS-ESS2-2, -4, -5, -6 and HS-ESS3-1, -2, -5, -6 once each, as Appendix K places them, with sound order (atoms and the periodic table, bonds and properties, water and Earth materials, reactions and the mole, energy, rates and equilibrium, Earth's energy and climate, resources and nuclear). Content is correct and within the assessment limits (no equilibrium constants, bond energy kept qualitative, qualitative rate relations). Safety notes cover vinegar strength, warm water at or below 40 °C with no kettle, and freezing in flexible bottles with headspace. Every assumes resolves and every hands_on is picked up.

Earlier findings: v100's eight FIRM rows. In the rows, none is a hard fault. "Remove product ... increases the amount of product at equilibrium" follows HS-PS1-6's own wording; the Unit 6 key's vessel-versus-recovered count is a course fix. "Any acid is teacher-diluted" is vague next to the vinegar limit in chem-water-earth-materials (SOFT). Three prerequisite-history items (grade 8 "warming water", the light contribution, grade 7 hazard forecasting) are handoff wording (SOFT). The load item (one-lesson reteaches against unit minutes) is a scope and unit-plan budgeting call. The frame's "a little air left" and the Earth budget credit are lower-layer items.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/science.csv | chem-reaction-rates | SOFT | safety specification | "any acid is teacher-diluted" leaves the stock open | "the only acid is household vinegar at no more than 5% acidity, dispensed by the teacher" | chemistry s06.md:106 |
| data/progressions/science.csv | chem-equilibrium-design | SOFT | content precision | "amount of product" can be read as product left in the vessel | after the list add: "(for product removal, the gain is in product formed and recovered, the yield)" | chemistry s06.md:162 key |
| data/progressions/science.csv | chem-thermal-equilibrium | SOFT | handoff history | credits grade 8 with "warming water"; grade 6 owns hot-to-cold transfer by particles | "Grade 8 applied energy transfer to whole objects; grade 6 owns the hot-to-cold particle account" | chemistry s05.md:38 check |
| data/progressions/science.csv | chem-earth-energy-climate, chem-resources-hazards-climate-human | SOFT | handoff history | the light check tests reflection and absorption, which Chemistry unit 7 already re-teaches; hazard forecasting was taught in grade 6, not used in grade 7 | name unit 7 as the light retrieval; "last used in grade 6" for s6-hazard-forecast | scope-and-sequence.md:39 |

For the lower layers:
- docs/courses/chemistry/frame.md:118 | "a little air left" must match the row's ample headspace and s03.md:120 (150 mL in a 250 mL flexible bottle).
- docs/courses/chemistry/s06.md:162 | the equilibrium key should count product formed and recovered, not only product left in the vessel.
- docs/courses/chemistry/s05.md:68, frame.md:124, s09.md:56 | the scored Earth surface budget should be a real HS-PS3-1 application, as the row names it, not review only.
- docs/courses/chemistry/scope-and-sequence.md | the one-lesson reteach promises for units 3 and 9 need minutes in the unit budgets, or a lighter in-unit repair recorded.

Counts: FIRM 0. SOFT 5. Lower-layer items 4.

<!-- read-hashes {"prog:science:10": {"data/progressions/science.csv#10": "a2ec83d3fd9e66e6"}} -->
