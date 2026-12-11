STATUS: FAIL
Line: unit english-language-development-grades-3-to-5 19

I read docs/courses/english-language-development-grades-3-to-5/s19.md in full, with its facts view (plan_facts.py). I checked it against the frame row for unit 19 and the lines that name it, the scope and sequence's unit 19 section and course-level checks, the days.csv rows for days 342 to 366, and progression rows g5-sc-explain, g5-si-explain and g5-sc-argue, going one hop to g4 and g6. I also read the host science cards and records the plan cites. As found, the plan matched the layers above: the day list word for word, kinds 7/5/10/2/1, retrieval on 343 and 346, frame withdrawal days, the mid-year check return on 406, and the safety and sensitivity controls. Its timings add up. One FIRM was found. The invented assessment record gave one millet seed a dry weight of 1 g. A millet seed weighs roughly 5 to 15 mg, so the number is about 100 times too large, and it is the number every item 2, 4 and 6 answer rests on. I fixed it in the plan. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s19.md:84 | FIRM | wrong fact (assessment text) | "The start weight is the seed's dry weight" makes one millet seed weigh 1 g. A millet seed weighs about 5 to 15 mg. | Changed to "The start weight is the dry weight of the seeds sown on that raft. The finish weight includes the whole plants and anything left of the seeds." In the key (lines 120 and 121), "the plant gained 4 g" became "the millet gained 4 g". |
| s19.md:94 | SOFT | item gives itself away | Item 2c calls it "Rui's conclusion" and "Lee's idea" and then asks students to label each as a measurement, a supported conclusion or a guess. The stem names two of the three labels, so the third can be found by elimination. | Write "Rui's view" and "Lee's view", and in the key use "Rui's view has support". |
| s19.md:94 | SOFT | wording | Item 2b names three students and then says "Compare the two reasons". | Write "Compare Asha's and Rui's reasons". |
| s19.md:17 / :92 | SOFT | part label | Part 1c says "Identify support for one step", but item 1c asks what an enlarged dot stands for. The caption "The dots are enlarged" also hints at the answer. | Rename the part to "Say what a model detail represents". |
| s19.md:27 | SOFT | layer-above drift | The level 1 and 2 SI cloze "We ___ so that ___" is not the g5-si-explain row's "We chose ___ because ___. As a result ___." The plan's cloze does serve the frame's "so that" look-for. | None in the plan; see For the layer above. |
| s19.md:103 | SOFT | weak item | Item 5a, "Record what the finch did", can be copied from the page. | Ask students to report it in a different order or tense, or from the picture only. |

Counts: 1 FIRM, 5 SOFT.

For the layer above:
- data/progressions/eld.csv g5-sc-argue: the level 1 and 2 cloze "Most of the material the plant added came from ___. The evidence is ___." does not match the frame row 19 and scope's "Plants get matter from ___ because ___." Pick one and make the other match.
- data/progressions/eld.csv g5-si-explain: the level 1 and 2 cloze "We chose ___ because ___. As a result ___." has no "so that", which is the look-for the frame and days.csv day 346 set. Suggest "We chose ___ so that ___."
- frame.md line 414 says the host runs "school days 21 to 48". Frame row 19 and line 201 say science grade 5 unit 2 is "days 18 to 41". Make them agree.
- scope-and-sequence.md line 404 has the typo "S.cience" (unit 21's line has "S.ocial" too).

For the layers below: none. Section plan u19 was not opened.

Late leans:
- g5-sc-explain leans on science:s5-food-energy-sun, which is first taught in science grade 5 week 8 (section 2.5, days 34 to 36). The ELD unit uses it from week 5 (day 342). Option (c): add a "Just in time:" note to days.csv day 342. It should say that the host energy cards T1 and T2 carry the sunlight-to-grass-food-to-cricket link, and that the teacher reads them aloud before any arrows. Not FIRM, because the plan's day 342 already builds on those cards.

Checked:
- The day list against days.csv, cell by cell (script). Kinds, codes, skills, and retrieval on 343 and 346.
- Frame withdrawal days for levels 1 and 2, 3 and 4, and 5 and 6 (347, 352, 353, 358, 362, 363) against the scope and days.csv notes.
- Minutes on days 343, 346, 350, 363, 364, 365 and 366, and marking time.
- Items: one ask per part, a new case (millet raft), key rows at three entry points with Seen and Not yet samples, and error letters that match the register.
- Error register sources: science s02.md error H (Following food energy, section 2.5 opener) and u01-1 Dot panels exist. Cited host files W19, A21, energy-components and harvest-log exist.
- Safety (records only), food privacy and home-language use. The family note in English and Spanish.
- Builds on, comes back (406, 387, 410, 413, 419, 428) and grade 6 handoffs, against days.csv and the progression.
- The APPROACH fields are all present. unitplan.py check: PASS.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s19.md line 84: the assessment record's start weight is now the dry weight of the seeds sown on the raft, and the finish weight covers the whole plants. Lines 120 and 121 of the key now say "the millet gained 4 g".
unitplan.py check: 0 failures on s19.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:19": {"docs/courses/english-language-development-grades-3-to-5/s19.md": "c7f2fee5b8939bbf"}} -->
