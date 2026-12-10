STATUS: PASS
Line: unit visual-arts-grades-k-to-2 12

Cold contributor read of `docs/courses/visual-arts-grades-k-to-2/s12.md` (Unit 12: Art for our community, days 181 to 192) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv` (`va-g2-show`, `va-g2-museum` and hops), `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/courses/UNIT-PLAN.md`. The unit plan matched the day list, standards, retrieval, works, ceremonial look-only rules, leave-out rules, and safety rules from the layers above, with 3 FIRM issues found in the plan (`work-card` withdrawal contradicting day 190 work-card use in `days.csv` and Field 5, bundled error letters C and E, and unlabeled respond-day minutes). All 3 FIRMs were fixed directly in `s12.md` and re-checked; `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:25 | FIRM | contradiction | Field 2 `Carried` states `work-card` is withdrawn on day 189 and used "from memory 189 to 190", contradicting `days.csv` day 190 and Field 5 line 49, which explicitly give the two cut-paper work cards as stimulus on day 190. | Clarify that the teacher-guided work-card reading scaffold is withdrawn on day 185 and the two work cards are used independently as stimulus on day 190 (while `exhibit-plan` and `display-prep step card` are withdrawn on day 189). |
| s12.md:49, 57, 89, 91 | FIRM | error-register | Error letters C and E each bundle two distinct misconceptions joined by "or" (C: names only one culture vs. gives only a similarity or only a difference; E: unrelated theme group vs. cannot state why a fitting piece fits), violating UNIT-PLAN.md Field 6. | Split C into C and D, shift old D to E, split old E into F and G, and update Field 5 wrong-answer letters and Field 7 groups. |
| s12.md:97 | FIRM | pacing | Respond day 192 lists mostly unlabeled numbers (`5 + 3 + 22 + 6 portfolio reflection + 4`). | Label all day 192 components in Field 7 (set-up 5, group call 3, small-group retry 22, portfolio reflection 6, clean-up 4 = 40 min). |

Counts: 3 FIRM, 0 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Day list matches `days.csv` word for word (days 181 to 192, kinds, goals, codes, notes).
- Standards (`VA:Pr4.1.2a`, `VA:Pr5.1.2a`, `VA:Pr6.1.2a`, `VA:Cn11.1.2a`), progression rows (`va-g2-show`, `va-g2-museum`), retrieval (`va-g1-show`, `va-g1-museum` on day 182), and models carried (`exhibit-plan`, `work-card`, display-prep step card withdrawn day 189) align with `frame.md`, `scope-and-sequence.md`, and `arts.csv`.
- Works studied (Anish Kapoor *Cloud Gate* 2006 living as of December 2026, Chinese *jianzhi* UNESCO 2009, Mexican *papel picado* ceremonial Day of the Dead altar use named plainly and looked at only, no imitation), rights lines, scoring guide, samples, and Goal map (9 teaching days, distinct exit/practice shapes).
- Safe-use rules copied word for word from `frame.md`; family notes in English and Spanish include work dates, ceremonial look-only and leave-out notice, outside-class permission, chosen name, unclaimed ids, and 18+ rule.
- Style rules: no em dashes, US spelling, "Curio Class" in full, no company/product names, under 1,600-word cap.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Resolved Field 2 `work-card` contradiction so teacher-guided reading is withdrawn on day 185 while the work cards serve independently as stimulus on day 190 (`s12.md`).
2. Split bundled error letters C and E into single-misconception letters C, D, E, F, G across Fields 5, 6, and 7 (`s12.md`).
3. Labeled all 40-minute components for respond day 192 in Field 7 (`s12.md`).
unitplan.py check: 0 failures on s12.md. Result after fixes: PASS.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:12": {"docs/courses/visual-arts-grades-k-to-2/s12.md": "683140e31ecb02b6"}} -->
