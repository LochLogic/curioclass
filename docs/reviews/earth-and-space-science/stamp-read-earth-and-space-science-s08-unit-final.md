STATUS: PASS
Line: unit earth-and-space-science 8

I read docs/courses/earth-and-space-science/s08.md in full, with its facts from data from plan_facts.py. I judged it against the frame (the unit 8 row, the Seams rows including s8-earth-sun-moon, the models table, course-level check 3, the safety and sensitivity bullets), the scope and sequence's unit 8 section and its tables, days.csv days 123 to 137, the progression rows ess-planetary-climates and ess-mars-water with their assumed rows, APPROACH-SCIENCE, UNIT-PLAN, the lens, the rubric and DEFAULTS. The unit plan agrees with the layers above:
- Day span 124 to 137, its three sections, the kinds and the day list all match.
- The sky log readiness check sits on day 123, with the reteach inside day 124's opening lesson (25 + 20 + 5 = 50), as the frame places it.
- Retrieval falls on days 125, 126, 130 and 131. The sitting is on day 136 and the respond day is day 137.
- The lamp, stream-table and Sun controls match the frame's safety words.
- The storyline runs from inverse-square sunlight to effective temperature, then a single layer that fails Venus worst, then a fitted layer count. After that come craters, channels, the delta tray and rover evidence, ending with where the water went. The model is revised on days 127, 128 and 133, and the transfer is to Europa and Gale.

I recomputed the teaching key for Venus, Earth and Mars (S, Te, one layer, the misfit, the fitted n) and Case I (871.04 W/m², 141.54 W/m², 223.5 K, 265.8 K, n about 1.46), and found them all right. I opened the Mars fact sheet: Bond albedo 0.250, black-body temperature 209.8 K, mean surface temperature about 214 K, and Earth's albedo 0.294 against a listed 254.0 K. These confirm the plan's inputs and its note on Earth. Every part fits its minutes. Verdict as found: PASS, with no FIRM faults.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:159, 163 | SOFT | supplies and cost | The plan budgets $60 for five clamp lamps, but day 125 runs one teacher demonstration lamp. | Budget one lamp and two bulbs, or say the other four lamps are spares shared with Environmental Science. |
| s08.md:163, 90 | SOFT | supplies | Days 125 and 131 call for eye protection and goggles, but the supplies list does not name goggles. | Add "goggles (school set)" to the day 125 and day 131 supply lines in field 8. |
| s08.md:17-20 | SOFT | three dimensions | The outcome table paraphrases the work but does not name each practice, core idea and crosscutting element, as APPROACH-SCIENCE field 2 asks. | Name the elements in each row: for example, "Practice: using mathematics and computational thinking; CCC: energy and matter". |
| s08.md:157 | SOFT | tools (rule 10) | The tool verdicts are given, but there is no TOOL-ASKS.md link. The course has no such file yet. | Add the link once the file exists. |
| s08.md:169 | SOFT | family note | The summary is one question and the safety rule. It does not say what students will do. | Add: "Students compare three planets' temperatures with one energy balance and argue from rover images." |

Counts: 0 FIRM, 5 SOFT.

For the layer above: optional, SOFT. days.csv day 127's goal says the single layer runs "Mars about 40 degrees warm". The fact sheet's mean of about 214 K gives +35.5 K. Suggested goal wording: "Mars about 35 degrees warm". Tooling note: plan_facts.py prints "CUR-ESS.22/23: no own-word line in the standards file; code not found", but data/standards/curio-science-electives.txt holds both lines (26 and 27).
For the layers below: none. No section plans exist.

Checked:
- Day list against days.csv; header, sections, kinds and days.
- Readiness on day 123 (1 + 3 + 3 + 3 = 10) and the reteach on day 124 (6 + 6 + 10 + 3, then two rounds of 3 + 4 + 3, then 5).
- Retrieval rows against the frame Seams and the scope table.
- All keys and arithmetic: the readiness items, the retrieval prompts (6 cm, half the box, 81^(1/4)), the three-planet table and Case I.
- Timing: day 125 (7 + 6 + 10 + 18 + 4 + 5), day 131 (5 + 5 + 16 + 15 + 4 + 5), day 136 (5 + 20 + 20 + 5, each case 20), day 137 (4 + 42 + 4).
- Look-fors and two samples on all six items; error letters; marking time.
- Safety:
  - the Sun rule, never observing alone, thunder;
  - the lamp at 60 W or less, never halogen, and the hot bulb;
  - spirit thermometers;
  - the tarp and spills.
- The three paths, the sky log's firsthand path against the supplied-record path, the image credits, and claims about water or life kept to the data.
- APPROACH-SCIENCE fields; unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:earth-and-space-science:8": {"docs/courses/earth-and-space-science/s08.md": "e01d05666b8a4dc4"}} -->
