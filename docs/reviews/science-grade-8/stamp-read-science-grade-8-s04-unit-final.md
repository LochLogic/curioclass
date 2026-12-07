STATUS: PASS
Line: unit science-grade-8 04 (trusted final read)

Read cold: docs/courses/science-grade-8/s04.md in full (with its generated facts from plan_facts.py), against the frame's unit 4 row, seams, models carried, safety and cross-subject lines; the scope and sequence's unit 4 section, course-level checks, standards table, band reservations and materials estimates; days.csv days 76 to 104 (scope, tools, supplies and safety); progression rows s8-earth-sun-moon, s8-gravity-mass, s8-gravity-solar-system and s8-solar-system-scale; the PE dimension lines; the science rubric and lens; DEFAULTS.md. Days, sections, kinds, codes, assessed days (97 mid, 103 end), readiness (day 76, response day 78, outgoing day 104) and retrievals (79, 82, 95, 98, 99) agree with the layers above. All item arithmetic checks (readiness shadow lengths match about 40 degrees north; T2 force values are proportional to the mass product; T4 scale lengths; 48 of 56 points, 86 percent). As found, the read failed on four FIRMs: the unit treated as one section 4.1 against its own section line and days.csv; days 88 and 90 overrunning 50 minutes; a per-group equipment list needing six lamps and optics sets while only three were budgeted; and an eclipse ticket stating that the moon passes through Earth's atmosphere. All four are fixed in s04.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-8/s04.md:7, 26, 65, 66, 75, 213 | FIRM | contradicts self and days.csv | "Lesson sets within section 4.1" spans days 77 to 104, "Section 4.1: Carries every part above", and every item owner reads "section 4.1", while line 5 and days.csv place six sections 4.1 to 4.6 | Line 7 "Lesson sets across sections 4.1 to 4.6"; line 26 "Sections 4.1 to 4.6: Carry every part above, each on the days named"; owners M1 "sections 4.1 to 4.3", M2 "section 4.4", T2 "sections 4.5 and 4.6"; line 213 "Sections 4.1 to 4.6 carry and revise" (done) |
| docs/courses/science-grade-8/s04.md:165 | FIRM | cannot run in its minutes | Days 88 and 90: 3 opening + 10 simulation show-why (U6) + two 20-minute rotations + 3 clean-up (field 8) = 56 of 50 minutes | Two 15-minute rotations: 3 + 10 + 30 + 3 = 46 of 50, with the arithmetic stated (done) |
| docs/courses/science-grade-8/s04.md:169 | FIRM | contradicts self | Field 8 gives one lamp per group of five on days 83 to 86 and 89 to 91, and one flashlight, prism and sealed container per group on days 94 and 95 (six groups, no rotation those days), but the allowance borrows three of each | "Borrow globes, eyewear and six each of lamps, flashlights, plastic prisms and sealed containers, one per group. Buying optics adds flashlights $36, prisms $30 and containers $12: $156 total." (78 + 36 + 30 + 12 = 156; matches the scope's "borrow six cool lamps") (done) |
| docs/courses/science-grade-8/s04.md:200 | FIRM | wrong fact in an item | Day 96 ticket: "the moon passes through a thicker layer of Earth's atmosphere"; the moon passes through Earth's shadow, while sunlight passes through the atmosphere | "the sunlight that reaches the moon crosses a dustier stretch of Earth's atmosphere than in the class case" (done) |
| docs/courses/science-grade-8/s04.md:66, 74 | SOFT | realistic data | M2 and T1 records report "slight warming" when quiet sound is absorbed by padding; the effect is far below what a class could detect | Say the model counts absorbed energy as warming too small to measure |
| docs/courses/science-grade-8/s04.md:76 | SOFT | layer agreement | days.csv day 102 retains an individual assessed model that includes gravity-governed stellar motion in the Milky Way; P1 scores only orbits and disk and calls the galactic part practice, with galactic motion scored in T3 instead. Evidence is complete across P1 and T3 | Add galactic motion to P1's scored components, or name the T3 route in the day 102 line |
| docs/courses/science-grade-8/s04.md:200 | SOFT | weak transfer | The day 96 ticket is the class red-moon case with one change | Use a different red-light case, such as a smoky sunset |
| docs/courses/science-grade-8/s04.md:39 | SOFT | one ask | Readiness item 1 asks two questions | Keep the brightness question; move the Sun inference to the response |
| docs/courses/science-grade-8/s04.md:17 | SOFT | focal practices | The frame's focal practice of obtaining, evaluating and communicating information is not named on a day (the scope's F8b is day 98) | Add "obtaining and communicating information on day 98" |
| docs/courses/science-grade-8/s04.md:129-145 | SOFT | sources | The error register is sourced "From memory" with no source to check | Mark each row "From memory; source to check" or name a misconceptions source |

Counts: 4 FIRM, 6 SOFT.

For the layer above: none
For the layers below: none (no unit 4 section plans are on file). Day pages must carry six lamp sets and six optics sets, and the 15-minute rotations on days 88 and 90.

Checked:
- Day span, sections, kinds, codes, assessed days, readiness, response and retrieval days against the frame, scope and days.csv
- Safety: cool battery LED lamps, no solar viewing, no lasers or glass, beams below faces, sealed water, eyewear, clean-up minutes; field 8 is stricter than days.csv on days 83 and 84 (no cord, eyewear)
- Items: one-ask shape, new cases, taught before assessed, the keys and arithmetic of every item, point totals and the minutes of each sitting (40 on day 97, 50 on day 103, 40 + 10 on day 104)
- Facts: phases, eclipses, seasons, light-wave model, gravity and mass, disk formation, galaxy nesting, scale conversions; unchecked facts are flagged "to be checked by the expert read"
- Storyline: the anchor, question board to lesson sets, model revisions by day, and a transfer end task
- unitplan.py check

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. s04.md lines 7, 26, 65, 66, 75, 213: section references now match sections 4.1 to 4.6.
2. s04.md line 165: day 88 and 90 rotations are 15 minutes, 46 of 50 minutes in all.
3. s04.md line 169: six lamps and six optics sets borrowed; the buying total is $156.
4. s04.md line 200: the day 96 ticket stem now has sunlight crossing the atmosphere.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-8:4": {"docs/courses/science-grade-8/s04.md": "893e7d094c361f22"}} -->
