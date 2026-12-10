STATUS: PASS
Line: unit visual-arts-grades-k-to-2 11

Cold contributor read of `docs/courses/visual-arts-grades-k-to-2/s11.md` (Unit 11: New from old, days 163 to 178) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv` (`va-g2-design`, `va-g2-judge` and hops), `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/courses/UNIT-PLAN.md`. The unit plan matched the day list, standards, four retrieval rows, works, Cn10 option, and safety rules from the layers above, with 3 FIRM issues and 1 SOFT found (bundled error letter C, missing showing-day and unlabeled respond-day minutes, and omitted dry-tools-only check/respond line in Field 8). All 3 FIRMs were fixed directly in `s11.md` and re-checked; `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s11.md:51, 95 | FIRM | error-register | Error letter C bundles two distinct misconceptions (object left unchanged / unclear new use vs. weak joins that fall apart), violating UNIT-PLAN.md Field 6. | Split C into C (unchanged or unclear new use) and D (weak tape, tab, or glue joins), shift old D to E and old E to F, and update Field 5 wrong-answer letters and Field 7 groups. |
| s11.md:20, 103 | FIRM | pacing | Showing day 175 (revision plus partner-class show plus portfolio choice) lacks a 40-minute arithmetic breakdown, and respond day 178 lists unlabeled numbers (`5 + 3 + 25 + 3 + 4`). | Add exact 40-minute breakdown for day 175 (set-up 5, revise event picture and tell change 10, show 17, portfolio choice and reflection 4, clean-up 4) and label all day 178 components in Field 7. |
| s11.md:108 | FIRM | safe-use | Field 8 omits explicit confirmation of dry drawing tools only on check/respond days (176 to 178). | Add `dry drawing tools only on check/respond days (176 to 178)` in Field 8. |
| s11.md:40-41 | SOFT | consistency | Field 4 lists last-use days for `va-g2-ideas` (159) and `va-g2-look` (143) as check days rather than final respond days (160, 144) used for grade 1 rows. | Optional: update to 160 and 144 on next edit. |

Counts: 3 FIRM, 1 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Day list matches `days.csv` word for word (days 163 to 178, kinds, goals, codes, notes).
- Standards (`VA:Cr2.3.2a`, `VA:Cn10.1.2a`, `VA:Re8.1.2a`, `VA:Re9.1.2a`), progression rows (`va-g2-design`, `va-g2-judge`), all four retrievals (day 164 `va-g1-design`/`va-g1-judge`, day 165 `va-g2-ideas`, day 168 `va-g2-look`), and models carried (`design-brief`, `reason-because`, join and event-scene step cards withdrawn before check days 176 to 177) align with `frame.md`, `scope-and-sequence.md`, and `arts.csv`.
- Works studied (El Anatsui 2006 living as of December 2026, "bottle caps" framing; Bruegel 1565 CC0), rights lines, Cn10 public/invented option marked the same, unseen assessment works, scoring guide, samples, and Goal map (13 teaching days, distinct exit/practice shapes).
- Safe-use rules copied word for word from `frame.md`; family notes in English and Spanish include work dates, optional home events, no content note needed, outside-class permission, chosen name, unclaimed ids, and 18+ rule.
- Style rules: no em dashes, US spelling, "Curio Class" in full, no company/product names, under 1,600-word cap.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Split bundled error letter C into single-misconception letters C and D (shifting old D to E and old E to F) across Fields 5, 6, and 7 (`s11.md`).
2. Added labeled 40-minute arithmetic for showing day 175 in Field 2 and respond day 178 in Field 7 (`s11.md`).
3. Added explicit dry-tools-only check/respond coverage (days 176 to 178) in Field 8 (`s11.md`).
unitplan.py check: 0 failures on s11.md. Result after fixes: PASS.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:11": {"docs/courses/visual-arts-grades-k-to-2/s11.md": "0ecdf0bcb0ada3a0"}} -->
