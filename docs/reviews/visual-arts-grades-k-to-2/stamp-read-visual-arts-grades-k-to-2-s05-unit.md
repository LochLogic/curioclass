STATUS: PASS
Line: unit visual-arts-grades-k-to-2 5

Cold contributor read of Unit 5 (`docs/courses/visual-arts-grades-k-to-2/s05.md`, "Same subject, two pictures", days 65 to 82) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `ncas-performance-standards-words.txt`, `APPROACH.md`, `arts.md`, and `UNIT-PLAN.md`. The plan aligns cleanly with the layers above on day span, standards, retrieval, works studied (Cassatt, Utamaro JP1526, and living artist Carmen Lomas Garza's *Tamalada* verified), 40-minute check/showing/respond arithmetic, and family notes. The read found 2 FIRM faults (multi-misconception error letters A, C, D in Field 6; day 79 omitted from Field 8's explicit dry/safe-use day list) and 1 SOFT note. Both FIRMs were fixed cleanly in `s05.md` and re-verified with `unitplan.py check`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/visual-arts-grades-k-to-2/s05.md:96-99 | FIRM | errors | Field 6 bundled two distinct errors into letters A (picks non-everyday vs. omits description), C (missing lines vs. missing prints), and D (unsafe physical handling vs. omits verbal safety rule), violating one misconception per letter. | Split Field 6 into seven single-misconception letters A to G and updated Field 5 wrong-answer mappings and Field 7 response groups accordingly. |
| docs/courses/visual-arts-grades-k-to-2/s05.md:110 | FIRM | safety | Field 8's day-by-day safe-use list named days 66 to 68, 69, 72 to 74, 76 to 78, and 80 to 82, omitting showing day 79. | Added day 79 to the dry-session safe-use line ("Days 66 to 68, 79 to 82: dry tool grips, blunt-tip scissors; no paint or clay on days 79, 81, 82."). |
| docs/courses/visual-arts-grades-k-to-2/s05.md:29 | SOFT | clarity | Field 3 `Builds on` parenthetically notes "(no Unit 4 day files exist yet)" even though Unit 5 builds on Unit 1 (`va-k-look`, `va-k-craft`). | Optional wording trim on next edit; left unchanged as non-blocking. |

Counts: 2 FIRM, 1 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Day span (65 to 82), kinds, goals, skills, codes, and day list word for word against `days.csv` via `plan_facts.py` and `unitplan.py check`.
- Field 2 compelling question, parts, limits, technique arc, showing, `Carried` models, step-card withdrawal (days 78, 80 before day 81 check), and works studied (Cassatt AIC 111442, Utamaro Met 54865/JP1526, Lomas Garza SAAM 1997.5 verified).
- Field 4 retrieval (`va-k-look`, `va-k-craft` on day 66, last used day 18, with 10-minute reteach).
- Field 5 items, unseen works, look-fors, two-level samples, goal map, and 40-minute arithmetic for days 79, 81, and 82.
- Field 6 error register, Field 7 response allocation, Field 8 verbatim frame safety rules and day coverage, Field 9 English/Spanish family notes, and house rules (no em dashes, US spelling, "Curio Class" in full, under 1,600 words).

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Split bundled error letters in `docs/courses/visual-arts-grades-k-to-2/s05.md` Field 6 into single-misconception letters A through G and updated Field 5 wrong answers and Field 7 response groups to match.
2. Added day 79 to the explicit safe-use day coverage in Field 8.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:5": {"docs/courses/visual-arts-grades-k-to-2/s05.md": "986b7161efe45305"}} -->
