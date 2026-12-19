STATUS: PASS
Line: delta unit:science-grade-6:4
RIPPLE: none

The change rewords prompts as direct tasks: readiness items 1 and 2 and the day 91 map task, the T item (MS-ESS1-4) prompt, with a matching sentence added to the T sample, and the exit tickets for days 96 and 112. It also updates the plate-motion tool line. Every key still answers its prompt, the arithmetic holds and the day 112 exit now gives the dates behind its "millions of years" answer. The unit still agrees with days.csv days 92 to 115 (numbers, kinds, codes, minutes). The parent diff touches only unit 6. Verdict: PASS, no edit.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/science-grade-6/s04.md:41 | SOFT | "Assess the one-hour stability claim" never states the claim, but the key opens "No;". | Name the claim: "the claim that the one-hour photographs prove the cliff is stable over every time span". |
| docs/courses/science-grade-6/s04.md:86 | SOFT | The day 96 exit names the wrong site in the student's claim, so "the second" can be guessed. The key still requires both rates (4 and 7 millimeters a year). | Optionally leave the faster site unnamed in the claim. |
| docs/courses/science-grade-6/s04.md:65 | SOFT | "Fit" in the T prompt and "fits the strip" in the T sample assume a strip, but the Cedar Basin packet gives no strip length. | State the strip length (about 46 centimeters) in the packet or the prompt. |
| docs/courses/science-grade-6/s04.md:89 | SOFT | "last week’s" uses a curly apostrophe; the rest of the file uses straight ones. | Use a straight apostrophe. |
| docs/courses/science-grade-6/s04.md:158 | SOFT | After "Verify live access", "Use sequenced printed maps" reads as unconditional; it is unclear whether the printed maps are the fallback. | Say "otherwise use sequenced printed maps". |

Counts: 0 FIRM, 5 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- T scale: 1 centimeter per 100 million years gives 46 centimeters for 4.6 billion years. Deposition at 400 million years is 4 centimeters and folding at 300 million years is 3 centimeters, so the dates are 1 centimeter apart. The new T sample sentence is correct, and the T prompt (order, dates, gaps, scale rationale) still covers all eight look-fors.
- Day 96 exit: 36 / 9 = 4 and 35 / 5 = 7 millimeters a year, so the second site is faster. The key matches.
- Day 112 exit: marine layers with ocean-floor slivers along a belt edge indicate a closed ocean basin. Folds dated 28 and 12 million years ago rule out a single seconds-long fault event. The key and its spatial and time contrast hold.
- Day 91: the map key (overlap along row 2, the earthquake at C3 outside the belt) fits the given grid cells. Minutes: 2 + 6 + 2 = 10.
- Tool: data/instruments.csv lists plate-motion-on-a-map as state "unsigned", note "Built, not signed off". This supports "listed as built and unsigned".
- Header days 92 to 115, sections and kinds still match days.csv. unitplan.py PASS.
Fixed and re-checked: none. unitplan.py check: PASS (docs/courses/science-grade-6/s04.md, not edited).

<!-- read-hashes {"unit:science-grade-6:4": {"docs/courses/science-grade-6/s04.md": "a9252aafaf71f121"}} -->
<!-- read-kind delta -->
