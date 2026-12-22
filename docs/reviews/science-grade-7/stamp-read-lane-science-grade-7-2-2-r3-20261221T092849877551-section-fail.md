STATUS: FAIL  
Line: section science-grade-7 2.2

I read the complete section plan, all 12 supporting pieces, the unit plan, the relevant course rules and data rows, and the five teaching days. The investigation builds coherently from controlled trials to repeated comparisons, amount models and measurable design requirements. Two FIRM findings remain. The instrument description misstates the relationship between temperature change and resolution, and the day 31 diagnostic example contradicts the unit error register. The second finding requires a coordinated data correction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/science-grade-7/u02-2.md:39` | FIRM | content | The plan says changes of 1 to 5 °C are “well inside the step” of a 0.1 °C thermometer. They span 10 to 50 steps. A change inside one step would be too small to resolve reliably. The supplied 3 g example also reaches a 7.5 °C rise at minute 4. | Replace the temperature justification with “A 0.1 °C display step gives ten steps per degree. The invented records include a rise of 7.5 °C. Check actual performance and safe limits before use.” |
| `docs/courses/science-grade-7/u02-2.md:22,34` | FIRM | key | E31 assigns F to a student who says that changing water and final temperature prevents isolation. That response confuses a measured output with a controlled input. F in `s02.md:119` means believing that changing several inputs identifies the cause. The response expressly denies that inference. The adjacent unclassified example recognizes essentially the same input-output confusion. | Replace the F example with “Water and salt mass could both change, and the results would still tell us what changing water alone did.” Keep the existing unclassified example and its written feedback. Synchronize the two CSV records below. |
| `docs/courses/science-grade-7/u02-2.md:39` | SOFT | content | Whole-gram target masses do not by themselves establish adequate weighing precision. With rounding to the nearest gram, a displayed 1 g could represent approximately 0.5 to 1.5 g. This affects comparisons of rise per gram, especially at the smallest mass. | Identify 1 g readings as nominal amounts, acknowledge rounding uncertainty and prefer the 0.1 g balance when available. Avoid interpreting small rate differences as established effects of salt mass. |
| `courses/science-grade-7/u02-2/pool.md:10-23` | SOFT | other | The wall has exactly ten rows for ten groups. A failed trial retained alongside its replacement needs an additional row. The individual Trial sheet has spare rows, but the wall instructions provide no overflow location. | Add spare rows or direct recorders to attach a labeled continuation sheet for failed trials and substitutes. |
| `docs/courses/science-grade-7/u02-2.md:145` | SOFT | other | The outstanding-work list still names the trial sheet, fallback records, four practice tables and user cards, all present in the section folder. | Remove the completed pieces from the list. Retain the local pretest, temperature limits and cleanup rehearsal. |

**Counts:** 2 FIRM, 3 SOFT.

**Data fixes for the lead:**

- `data/plans/science-grade-7/wrongs.csv:154`, item `s02-X31`, error `F`. Replace `shown` with “Water and salt mass could both change, and the results would still tell us what changing water alone did.” Retain `F`.
- `data/plans/science-grade-7/items.csv:125`, item `s02-X31`. Replace the incorrect sample following the separator in `samples` with the same revised F example. Preserve the stem, correct answer and look-fors.
- The governing goal in `days.csv:32` is “Vary the amount of one substance and record temperature over equal time intervals.” The governing plan line in `s02.md:99` is “Names the one variable changed and two kept the same in a supplied trial record, and says what its interval readings show.” These corrections preserve both demands.

**For the layer above:**

- `docs/courses/science-grade-7/s02.md:134` and `scope-and-sequence.md:171` allow approximately 120 gloves. Six sessions with ten handlers and one gloved teacher require at least `6 × 11 × 2 = 132` individual gloves before contaminated or damaged gloves are replaced. Change the allowance to at least 132 gloves plus replacements and update the provisional cost if necessary. The [secondary-school laboratory safety guidelines](https://www.acs.org/content/dam/acsorg/about/governance/committees/chemicalsafety/publications/acs-secondary-safety-guidelines.pdf) require contaminated gloves to be changed promptly.
- `scope-and-sequence.md:25,107` places MS-ETS1-4 teaching on day 26 and days 31 to 40, while `days.csv:31` and `s02.md:178` also assign it to day 30. Add day 30 to the scope coverage line for the repeated design comparison, or reconcile the coding at the owning layer. The section follows the assigned day row.

**For the layers below:** No day-level FIRMs. Day 31 needs the corrected diagnostic examples in the generated teacher key. The remaining day suggestions appear below.

**Checked / not checked:**

- Read all eleven section fields, all supporting pieces and the complete unit plan. Checked the specified portions of the frame, scope and sequence, defaults, engine rules, lesson-day rules, section-plan rules and repository read rules.
- Compared all five exit stems, answers and wrong-answer examples against the CSV records. The printed copies agree with their records, including the diagnostic fault above. Verified the practice-rate calculations, repeat evidence and simulated amount readings.
- Checked the [OpenSciEd Unit 7.2 overview](https://openscied.org/instructional-materials/7-2-chemical-reactions-energy/) and the archived teacher editions for lessons 2 through 5, including lesson 2 page 22 for hydrogen evidence. The adaptation retains the relevant investigation and design sequence. The salt substitution is explicit.
- Verified the directions of temperature change against the [University of Washington heat-of-solution demonstration](https://chem.washington.edu/lecture-demos/heat-solutions). Checked the standard boundaries against [MS-PS1-6](https://www.nextgenscience.org/pe/ms-ps1-6-matter-and-its-interactions) and [MS-ETS1-4](https://www.nextgenscience.org/pe/ms-ets1-4-engineering-design).
- The [laboratory layout guidance](https://www.acs.org/education/policies/middle-and-high-school-chemistry/classroom-and-lab-facilities/lab-layout.html) reports a recommended maximum of 24 students. The proposed 30-student wet route therefore needs particular attention in the local supervision and room-capacity review. The existing paper fallback preserves a route when those conditions fail.
- Both requested day-shape reports ran. Neither named section 2.2 or days 29 to 33. Their findings concerned section 1.1.
- The full `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. The frame check returned zero failures. Direct nonprinting lesson checks returned zero failures for all 12 pieces.
- No physical trial, local stock-sheet inspection, room rehearsal, rendered-page check or full blind key read was performed. No factual finding rests on memory alone.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-7:2.2": {"courses/science-grade-7/u02-2/contrast.md": "09aa93d34777bf18", "courses/science-grade-7/u02-2/fallback.md": "7c2385329c9d7021", "courses/science-grade-7/u02-2/key-rates.md": "04e12c193ee853f0", "courses/science-grade-7/u02-2/opener.md": "dbb1ee5f6c6fc7ad", "courses/science-grade-7/u02-2/plans.md": "f1acb1c15fb18686", "courses/science-grade-7/u02-2/pool.md": "f593b81cc39f7015", "courses/science-grade-7/u02-2/rates.md": "7c1d914341a2bf84", "courses/science-grade-7/u02-2/ratio.md": "9d507cbb5c92e008", "courses/science-grade-7/u02-2/repeat.md": "d1f95a41c7f4573e", "courses/science-grade-7/u02-2/rise.md": "303cf1885c16fb7f", "courses/science-grade-7/u02-2/trials.md": "2676a701b975194c", "courses/science-grade-7/u02-2/users.md": "4d2469fadcf3dcf3", "docs/courses/science-grade-7/u02-2.md": "3dfa2bcb09c615a0"}} -->
