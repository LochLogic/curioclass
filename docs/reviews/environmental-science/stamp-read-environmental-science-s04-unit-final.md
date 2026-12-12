STATUS: FAIL
Line: unit environmental-science 4

I read docs/courses/environmental-science/s04.md cold and in full, with its facts from data (plan_facts.py). I judged it against the frame (the unit 4 row, the unit-by-unit row, course-level checks, seams rows 42 to 45, cross-subject leans and the safety bullets), the scope and sequence (unit 4, the check 1 respond day 54, coverage), days.csv days 54 to 69, the progression rows env-energy-systems and env-energy-transition with their assumed rows, DEFAULTS.md, the science lens, APPROACH-SCIENCE.md and UNIT-PLAN.md. The plan agrees with the layers above. That covers the day 54 readiness check after 40 minutes of response, the day 56 15-minute repair, the retrievals on days 56, 58, 59, 61 and 62, the day 65 model revision, the day 68 sitting and day 69's response with unit 5's readiness check. I re-worked every number in Record A, Record B and the evidence strip:
- the rankings
- the evening shortfalls 3, 9 and 16, with 6 unmet
- the D shares, which sum to 100
- the 83.3% and 67.6% relative changes
- the fixed-demand split of 13.6 and 32.4
- the timing of the cost flip

All are right, and the time blocks add to 50. The read found one FIRM: the meets sample for item 2 tied each source's evening coverage to its capacity factor. That is error D, which the same sample and the register name as an error, so the key contradicted itself. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/environmental-science/s04.md:104 | FIRM | key contradicts itself | The meets sample for item 2 said "Nuclear, gas and coal at 90%, 87% and 85% each cover this evening alone. Hydro at 54% needs 3 more...". That credits annual capacity factors with evening delivery (error D), while the same answer says they cannot promise it. The coverage comes from the 18, 13, 7 and 0 MWh available. | Replaced with: "Nuclear, gas and coal each have 18 available, so each covers the 16 alone. Hydro's 13 needs 3 more, wind's 7 needs 9. Solar's zero needs 16, so even full storage leaves 6 unmet. Capacity factors of 90%, 87%, 85%, 54%, 36% and 25% are annual averages and cannot promise an evening output." |
| docs/courses/environmental-science/s04.md:67 | SOFT | time | Day 68 is tight. Item 3 (shares, two relative changes, the model, the fixed-demand test) gets 10 minutes, and item 4 (five rivals tested) gets 11. | Allow a table answer for item 3's shares, or move 2 minutes from reading to item 3. |
| docs/courses/environmental-science/s04.md:82 | SOFT | case | The frame and days.csv say "an unseen country's grid record"; the plan uses invented Norvale. This is allowed if said aloud to be invented (DEFAULTS), but a real record would be stronger. | Say aloud that Norvale is invented, or swap in a real national record redrawn as our table. |
| docs/courses/environmental-science/s04.md:12 | SOFT | fact | The plan sources "0.7% in 2024" to DUKES 2025. This read could not confirm the exact figure from the government pages it opened. | Mark it "source to check" until the DUKES 2025 generation table is read. |
| docs/courses/environmental-science/s04.md:5 | SOFT | header | Field 1 gives no section days and no days by kind (same pattern as the course's other plans). | Add "4.1 days 55 to 60; 4.2 days 61 to 69; understanding 7, fluency 1, application 5, check 1, respond 1." |
| docs/courses/environmental-science/s04.md:169 | SOFT | tools | The tool verdict has no TOOL-ASKS.md link (that file is not written yet). | Add the link once TOOL-ASKS.md exists. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none found (the section plans were not opened)

Checked:
- Day list against days.csv (gate), span 55 to 69, sections, kinds, codes, the assessed day 68, the respond day 69 with unit 5's readiness check, readiness on day 54, and the day 56 repair minutes.
- Readiness and retrieval rows against the frame seams and the progression assumes rows. Chemistry days 133 and 159 and the comes-back days 102, 143 and 144 confirmed in days.csv.
- Anchor, question board groups, three dimensions, model from day 55 revised on day 65 and rebuilt in item 3.
- End-of-unit items: one per part of CUR-ENV.8 and CUR-ENV.9, unseen cases, owners, look-fors with two samples, error letters. All arithmetic re-worked.
- Facts: Ratcliffe-on-Soar closing in September 2024 (DUKES 2025, web), the 2012 coal share as the frame states, the carbon price floor from 2013, and the AEO2015 cost figures and UNECE life-cycle values as cited.
- Social studies leans on days 59, 63 and 64 as the frame's if-later lines; climate taught as the evidence shows on day 61; no student asked for a political view.
- Day 57 safety and set-up (low voltage, no mains, lamps cooled and kept from water), timing, tiers and the $80 route (3 meters × 4 turns covers 10 trios), no-kit path, family note, sources.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s04.md field 5, item 2's meets sample (line 104): evening coverage is now tied to the energy available, and capacity factors are named as annual averages.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:environmental-science:4": {"docs/courses/environmental-science/s04.md": "2f85577c49bbe71d"}} -->
