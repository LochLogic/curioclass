STATUS: PASS
Line: unit visual-arts-grades-k-to-2 10

Cold contributor read of `docs/courses/visual-arts-grades-k-to-2/s10.md` (Unit 10: Many ways to solve it, days 145 to 160) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv` (`va-g2-ideas`, `va-g2-revise` and hops), `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/courses/UNIT-PLAN.md`. The unit plan matched the day list, standards, retrieval, works, and safety rules from the layers above, with 3 FIRM issues found in the plan (bundled error letters C and E, missing showing-day and unlabeled respond-day minutes, and omitted dry-tools-only check/respond line in Field 8). All 3 FIRMs were fixed directly in `s10.md` and re-checked; `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:49-50, 87, 89 | FIRM | error-register | Error letters C and E each bundle two distinct misconceptions joined by "or" (C: missing question vs. sculpture unrelated to question; E: talks only about own work without asking vs. answers without naming an art choice), violating UNIT-PLAN.md Field 6. | Split C into C and D, shift old D to E, split old E into F and G, and update Field 5 wrong-answer letters and Field 7 groups. |
| s10.md:21, 95 | FIRM | pacing | Showing day 157 lacks a 40-minute arithmetic breakdown, and respond day 160 lists unlabeled numbers (`5 + 3 + 25 + 3 + 4`). | Add exact 40-minute breakdown for day 157 (set-up 5, table set-up and display walk 25, partner share 6, clean-up 4) and label all day 160 components in Field 7. |
| s10.md:100 | FIRM | safe-use | Field 8 omits explicit confirmation of dry drawing tools only on check/respond days (159, 160). | Add `dry drawing tools only on check/respond days (159, 160)` in Field 8. |

Counts: 3 FIRM, 0 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Day list matches `days.csv` word for word (days 145 to 160, kinds, goals, codes, notes).
- Standards (`VA:Cr1.1.2a`, `VA:Cr1.2.2a`, `VA:Cr3.1.2a`), progression rows (`va-g2-ideas`, `va-g2-revise`), retrieval (`va-g1-ideas`, `va-g1-revise` on day 146), and models carried (`sketchbook`, `talk-about-choices`, standing-paper step card withdrawn before day 159 check) align with `frame.md`, `scope-and-sequence.md`, and `arts.csv`.
- Works studied (Asawa 1955, Clark 1960, Do Ho Suh 2000 living as of December 2026), rights lines, scoring guide, samples, and Goal map (14 teaching days, distinct exit/practice shapes).
- Safe-use rules copied word for word from `frame.md`; family notes in English and Spanish include work dates, plain Asawa wartime-camp line with no role play, outside-class permission, chosen name, unclaimed ids, and 18+ rule.
- Style rules: no em dashes, US spelling, "Curio Class" in full, no company/product names, under 1,600-word cap.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Split bundled error letters C and E into single-misconception letters C, D, E, F, G across Fields 5, 6, and 7 (`s10.md`).
2. Added labeled 40-minute arithmetic for showing day 157 in Field 2 and respond day 160 in Field 7 (`s10.md`).
3. Added explicit dry-tools-only check/respond coverage (days 159, 160) in Field 8 (`s10.md`).
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:10": {"docs/courses/visual-arts-grades-k-to-2/s10.md": "d43d4c001aa96e20"}} -->
