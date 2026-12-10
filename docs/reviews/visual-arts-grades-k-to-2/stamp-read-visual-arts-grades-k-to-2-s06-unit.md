STATUS: PASS
Line: unit visual-arts-grades-k-to-2 6

Cold contributor read of Unit 6 (`docs/courses/visual-arts-grades-k-to-2/s06.md`, "Looking closely for ideas", days 83 to 98) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `ncas-performance-standards-words.txt`, `APPROACH.md`, `arts.md`, and `UNIT-PLAN.md`. The plan aligns with the layers above on day span, standards, retrieval (`va-k-ideas`, `va-k-revise` on day 84; `va-g1-craft` on day 85), verified works studied (Dürer's *Young Hare*, living sculptor Andy Goldsworthy's *Roof* at NGA, and Emperor Huizong's *Finches and bamboo* at the Met), 40-minute arithmetic, and family notes. The read found 2 FIRM faults (multi-misconception error letters B and C in Field 6; hands-on making days 94 to 95 and dry check/showing days 96 to 98 not explicitly listed in Field 8's safe-use detail) and 1 SOFT note. Both FIRMs were fixed cleanly in `s06.md` and re-verified with `unitplan.py check`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/visual-arts-grades-k-to-2/s06.md:96-97 | FIRM | errors | Field 6 bundled two distinct errors into letter B (fewer than two research drawings vs. memorized symbol instead of observation) and letter C (everyday words instead of art words vs. omitting choice or change). | Split Field 6 into five single-misconception letters A to E and updated Field 5 wrong-answer mappings and Field 7 response groups accordingly. |
| docs/courses/visual-arts-grades-k-to-2/s06.md:108 | FIRM | safety | Field 8 listed found-object hand-washing days as "84, 86, 87, 89, 91 to 93, 98", omitting hands-on finishing/revision days 94 and 95 and not explicitly noting no paint or clay on showing/check/respond days 96 to 98. | Expanded found-object handling days to "84, 86, 87, 89, 91 to 95, 98" and added "no paint or clay on days 96 to 98". |
| docs/courses/visual-arts-grades-k-to-2/s06.md:29 | SOFT | clarity | Field 3 `Builds on` parenthetically notes "(no Unit 5 day files exist yet)". | Optional wording trim on next edit; left unchanged as non-blocking. |

Counts: 2 FIRM, 1 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Day span (83 to 98), kinds, goals, skills, codes, and day list word for word against `days.csv` via `plan_facts.py` and `unitplan.py check`.
- Field 2 compelling question, parts, limits, technique arc, showing, `Carried` models, step-card withdrawal (days 92, 95, 96 before day 97 check), and works studied (Dürer Albertina 3073, Goldsworthy NGA 2005.86.1, Huizong Met 39936 verified).
- Field 4 retrieval (`va-k-ideas`, `va-k-revise` on day 84 with 10-minute reteach; `va-g1-craft` on day 85).
- Field 5 items, look-fors, two-level samples, goal map, and 40-minute arithmetic for days 96, 97, and 98.
- Field 6 error register, Field 7 response allocation, Field 8 verbatim frame safety rules and day coverage, Field 9 English/Spanish family notes, and house rules (no em dashes, US spelling, "Curio Class" in full, under 1,600 words).

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Split bundled error letters B and C in `docs/courses/visual-arts-grades-k-to-2/s06.md` Field 6 into single-misconception letters A through E and updated Field 5 wrong answers and Field 7 response groups to match.
2. Updated Field 8 safe-use day coverage to include days 94 to 95 for found-object handling/hand washing and explicitly note no paint or clay on days 96 to 98.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:6": {"docs/courses/visual-arts-grades-k-to-2/s06.md": "5d481b84f550de35"}} -->
