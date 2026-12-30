STATUS: FAIL  
Line: section chemistry 2.1

I read the complete section plan, all 12 supporting pieces, the unit plan, the relevant course rules and ledger rows, and the handoffs into and out of the section. The sequence preserves the initial investigation, readiness repairs and independent transfer cases. One required teaching comparison is missing from the supplied materials. The section needs a correction before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u02-1/opener.md:25-34` | FIRM | content | The teacher must point to carbon joined to carbon in glucose and compare it with carbon dioxide. The board supplies atom totals only. `inset.md:35-38` supplies molecular formulas, which do not show connectivity. This breaks the supplied-structures limit in `s02.md:22` and the promised labeled comparison in `s02.md:48`. The home route receives the same incomplete comparison. | Add a labeled carbon-chain fragment of glucose, `…C–C…`, and a carbon dioxide molecule, `O=C=O`, to the day 18 board comparison. Explain that the fragment omits other atoms and bonds. Include both in the home extract. |
| `docs/courses/chemistry/u02-1.md:31` | SOFT | other | “More than ten of thirty” works for thirty students but loses the proportional rule for smaller classes. `UNIT-PLAN.md:114` requires more than a third everywhere. | Replace the head count with “more than a third of the class.” |
| `docs/courses/chemistry/u02-1.md:64` | SOFT | content | “Contact arrows” is misleading for separated charged patches. The inset and `s02-P17-1` correctly ask for electric forces across a gap. | Use “missing electric-force arrows” here, in `opener.md:11` and in the corresponding day 17 direction. |
| `docs/courses/chemistry/u02-1.md:66` | SOFT | engine | The section calls the work Groups but assigns two students per team. `ENGINES.md:36-37` distinguishes Partners from Groups. The actual pairing, jobs and individual records are workable. | Use Partners in both the section and day 17 heading. Explain that students compare observations before making their individual explanatory drawings. |
| `docs/courses/chemistry/u02-1.md:118` | SOFT | other | The instruction to check “reused grade 7 process illustrations” conflicts with the original-work credit on `process.md:6` and the original-material decision in `source-map.csv:5`. The ledger identifies the earlier case as review. | Describe the drawings as original illustrations revisiting the grade 7 case. Identify the supporting chemistry references and remove the unsupported assertion of illustration reuse. |
| `courses/chemistry/u02-1/opener.md:11` | SOFT | timing | “Use the same four minutes” can be read as simultaneous folder returns and hook work. The plan actually allocates four minutes to each. | Say “Use the next four minutes for the recording or Coin sequence.” |

Counts: 1 FIRM, 5 SOFT

**Data fixes for the lead:**

- `data/plans/chemistry/errors.csv:24`, stretch 2, letter K. Remove the unused draft assignment of K to the bead claim. The unit register ends with J, `s02.md:104` requires descriptive treatment of other errors, and `wrongs.csv:157` correctly uses `x`. Preserve descriptive feedback on this claim.
- `data/plans/chemistry/ledger.csv:1752`, day 17, `Charge and trial axes`. Change the note to “Use the charge patches before the drop forecasts. Read the water model and trial grid after the forecasts.” The current note puts the entire inset after the forecast.

**For the layer above:** none.

**For the layers below:** Day 18 needs the independent-work correction in the days report. Day 19 also needs attention at the receiving end. `u02-1.md:36-37` promises a fresh processing repair and restoration of intact groups with motion. `u02-2/d019.md:55,87` gives one priority strip, with only a written cue for a dual miss and two minutes on the short route. `u02-2/support.md:17` and `items.csv:188` omit motion entirely. Add motion to the condensation strip and key. Preserve the five-minute repair in both schedules and provide a way for students missing both relationships to act on both cues. This receiving-page fault is outside the two days being graded here.

**Checked / not checked:**

- Read `lessons.txt` first, then the full section and pieces, the complete unit plan, relevant frame and scope lines, defaults, engine rules, lesson-day requirements and section-plan rules.
- Checked the relevant days, items, wrong answers, errors, materials, handbacks, standards parts, source records, source map, hard-to-see entries and ledger records. Neither section exit repeats an end-of-unit case.
- Checked the invented coin frames, charge signs, atom totals, trial graph, solid-link counts, cooling-panel atom inventory and matched-condition liquid table. The comparisons and counts are consistent.
- Verified scientific background against [Intermolecular Forces](https://openstax.org/books/chemistry-2e/pages/10-1-intermolecular-forces), [Properties of Liquids](https://openstax.org/books/chemistry-2e/pages/10-2-properties-of-liquids), [Phase Transitions](https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions), [The Solid State of Matter](https://openstax.org/books/chemistry-2e/pages/10-5-the-solid-state-of-matter), [Physical and Chemical Properties](https://openstax.org/books/chemistry-2e/pages/1-3-physical-and-chemical-properties), [Polyethylene production](https://faculty.washington.edu/finlayso/Polyeth/Group_A/page7.html) and [Filtration Overview](https://chem.libretexts.org/Courses/Meredith_College/Organic_I_Techniques/02%3A_Filtration/2.01%3A_Filtration_Overview).
- The anticipated misconceptions are explicitly from memory. The invented measurements and proposed timings have not been tested with students. No actual coin recording was available in the section folder. The labeled paper fallback is available.
- Both verbose day-shape reports ran. Neither named section 2.1 or its days. Other sections had engine-order findings. `frame.py check chemistry` returned zero failures.
- The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. Direct in-memory piece checks and additional piece gates returned no failures. Printed size and pagination remain unverified.
- No files changed. No previous reviews, build output, scratch files or Git history consulted.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:2.1": {"courses/chemistry/u02-1/coins.md": "e127445f5de59f31", "courses/chemistry/u02-1/family.md": "52c22f07a2129381", "courses/chemistry/u02-1/inset.md": "f92dd4fb90550328", "courses/chemistry/u02-1/key-readiness.md": "4241109a73eafe0e", "courses/chemistry/u02-1/liquids.md": "955325953c492732", "courses/chemistry/u02-1/opener.md": "a453566db44de72a", "courses/chemistry/u02-1/overlay.md": "ed2ce4055feca2d8", "courses/chemistry/u02-1/panel-18.md": "aed0a5d36923d4d6", "courses/chemistry/u02-1/process.md": "180d097c01d403a6", "courses/chemistry/u02-1/readiness.md": "4047052fe6d39b12", "courses/chemistry/u02-1/record.md": "0061f0e0e5be77eb", "courses/chemistry/u02-1/states.md": "d5ae337dc8450079", "docs/courses/chemistry/u02-1.md": "4468221eeb9f8f59"}} -->
