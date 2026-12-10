STATUS: PASS
Line: unit visual-arts-grades-k-to-2 8

Cold contributor read of Unit 8 (`docs/courses/visual-arts-grades-k-to-2/s08.md`, "At the museum", days 117 to 128) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `ncas-performance-standards-words.txt`, `APPROACH.md`, `arts.md`, and `UNIT-PLAN.md`. The plan aligns with the layers above on day span, standards, play-acting leave-out (job-card sort as full equal and scored form), burial-object sensitivity for *Hippopotamus ("William")* (Met 544227/17.9.1 verified), living Oaxacan *alebrije* carvers, retrieval (`va-k-show`, `va-k-museum` on day 118), 40-minute arithmetic across days 126, 127, and 128, safe-use coverage across days 117 to 128, and family notes. The read found 1 FIRM fault (letter D in Field 6 bundled three distinct errors) and 1 SOFT note. The FIRM was fixed cleanly in `s08.md` and re-verified with `unitplan.py check`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/visual-arts-grades-k-to-2/s08.md:97 | FIRM | errors | Field 6 letter D bundled three distinct errors: omitting when/where/how on the exhibit-plan card, omitting the child's own question/answer, and leaving the piece unmounted or unlabeled. | Split letter D into single-misconception letters D (incomplete exhibit-plan card), E (omits own question or answer), and F (unmounted or unlabeled piece), and updated Field 5 wrong-answer mappings and Field 7 response groups accordingly. |
| docs/courses/visual-arts-grades-k-to-2/s08.md:28 | SOFT | clarity | Field 3 `Builds on` parenthetically notes "(no Unit 7 day files exist yet)". | Optional wording trim on next edit; left unchanged as non-blocking. |

Counts: 1 FIRM, 1 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Day span (117 to 128), kinds, goals, skills, codes, and day list word for word against `days.csv` via `plan_facts.py` and `unitplan.py check`.
- Field 2 compelling question, parts, limits, sensitivity controls (William burial object looked at only; *alebrije* no copying; acting leave-out), `Carried` models (`exhibit-plan`, `work-card` introduced here), step-card withdrawal (days 124, 125 before days 126 to 127 checks), and works studied.
- Field 4 retrieval (`va-k-show`, `va-k-museum` on day 118, last used day 64, with 10-minute reteach).
- Field 5 items across check days 126 and 127, unseen everyday object card, look-fors, two-level samples, goal map, and 40-minute arithmetic for days 126, 127, and 128.
- Field 6 error register, Field 7 response allocation, Field 8 verbatim frame safety rules covering all days 117 to 128, Field 9 English/Spanish family notes, and house rules (no em dashes, US spelling, "Curio Class" in full, under 1,600 words).

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Split bundled error letter D in `docs/courses/visual-arts-grades-k-to-2/s08.md` Field 6 into single-misconception letters D, E, and F, and updated Field 5 wrong answers and Field 7 response groups to match.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:8": {"docs/courses/visual-arts-grades-k-to-2/s08.md": "70e1b388ce7028bf"}} -->
