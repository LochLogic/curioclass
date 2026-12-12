STATUS: PASS
Line: unit english-language-development-grades-9-to-12 21

I read s21.md in full, along with its rendered facts. I checked it against the frame row for unit 21 and the lines that name it (frame lines 50 to 100, 226, 235, 262, 292, 456), the scope and sequence unit 21 section and the grade 11 checks, days.csv days 355 to 368 and the later rows (369, 376, 387, 401, 515), the progression row g11-sc-explain with its hops (g10-sc-explain, g12-sc-explain), and g10-si-explain for the SI review. I also checked Physics s03.md for the host. The day list matches days.csv word for word. Kinds are 4/2/5/2/1. Frames come off as the scope sets: levels 5 and 6 after 359, levels 3 and 4 on 365, and levels 1 and 2 lose the cloze on 365 and keep the bank. The retrievals on 356, 359 and 362 are covered. The physics in the model, the test passage, the log and the sketch keys is right: the inverse-square rule with both masses fixed, the velocity direction on the outward arc, and pull toward the planet. The end test covers both SC Explain ids with look-fors and two samples per level, and every part fits its minutes (366 is 4+2+8+30+1; 367 is 2+30+12+1; respond day 3+32+8+2). No FIRM found. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s21.md:135-139, 151 | SOFT | host text | The model is a Curio Class companion (*The next dot*), not the Physics unit's own explanation, because Physics unit 3's texts (*Force and field guide*, *Testing a spacecraft forecast*) are planned and not yet written. The plan says so. | When the Physics texts exist, take the 356 paragraph from *Force and field guide*, or check *The next dot* against it. |
| s21.md:28 | SOFT | comes back | The list leaves out unit 22 day 376, which retrieves g11-sc-explain. "Unit 22 opens with argument on 369" is not a return of explain. | Replace "Unit 22 opens with argument on 369." with "Unit 22 day 376 retrieves the relation for three minutes." |
| s21.md:26 | SOFT | wording | "Day 354 has no lesson file yet." is not about where the unit sits. | Cut the sentence. |
| s21.md:62 | SOFT | item | Item 1b can be passed by elimination: the log shows only d and 1/d². | Add a distractor quantity to the log (for example "d squared, for the area of the light spread"), or fold 1b into 2a. |
| s21.md:151-155 | SOFT | sources | Field 10 does not record the unused check that days.csv 366 requires for the Tavri passage. This read searched docs/ and data/ and found no other use. | Add "Unused check done 2026-12-12: the Tavri passage and log appear nowhere else in docs/ or data/." |
| s21.md:145 | SOFT | wording | The English family note says "gravity bends an orbit". Gravity bends a path into an orbit. | "We explain how gravity bends a path into an orbit." |

Counts: 0 FIRM, 6 SOFT.

For the layer above: days.csv day 359 sets the look-for "one 'which allows' clause" a day before day 360 introduces that form. The plan copes by lending the clause from the model. Suggested change: in the 359 look-for, add "(lent from the model; taught on day 40)", or swap the goals of 359 and 360. Optional; it is not a fault in the plan.
For the layers below: none. No section plan u21-*.md exists. The future day pages should take the host paragraph from Physics unit 3's *Force and field guide* once it is written.

Late leans:
- g11-sc-explain on science:phys-wave-technologies (Physics unit 6, week 16): (d) stands as written. The frame leaves wave technologies out of unit 21 ("If later... not used"), and the plan says so (s21.md:28). No row depends on that host.

Checked:
- Header, span, kinds and host against the frame, scope and days.csv.
- Ids against wida-2020-words.txt (lines 13, 85, 86).
- Progression forms, words, entry points and withdrawal days.
- Retrievals: 356 (5 + 5 minutes), 359 and 362.
- End test: new invented moon passage, one ask per prompt, look-fors with samples per level, the move to the next entry point, the accommodations line. Trio timing: three rotations of 100 + 20 seconds.
- Marking 10 + 75 minutes.
- Exits: new cases, kinds produce.
- Physics facts (inverse square, the chemistry retrieval fact).
- Safety (no swinging objects), sensitivity and home-language notes, family note in English and Spanish, logic model line, unitplan.py.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s21.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-development-grades-9-to-12:21": {"docs/courses/english-language-development-grades-9-to-12/s21.md": "a6ad414f22f9d232"}} -->
