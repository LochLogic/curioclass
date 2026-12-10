STATUS: PASS
Line: unit visual-arts-grades-k-to-2 9

Cold contributor read of `docs/courses/visual-arts-grades-k-to-2/s09.md` (Unit 9: How places feel, days 129 to 144) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv` (`va-g2-look`, `va-g2-craft` and hops), `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/courses/UNIT-PLAN.md`. The unit plan matched the day list, standards, retrieval, works, and safety rules from the layers above, with 4 FIRM issues found in the plan (bundled error letters C and D, missing showing-day and unlabeled respond-day minutes, broken `TOOL-ASKS.md` reference without a `does not exist` verdict or color-accessibility line, and omitted scissors/water-basin hazards on days 137 and 144). All 4 FIRMs were fixed directly in `s09.md` and re-checked; `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s09.md:48-49, 87-88 | FIRM | error-register | Error letters C and D each bundle two distinct misconceptions joined by "or" (C: sorting by subject vs. no visual clue; D: unrelated subject vs. unmixed paint), violating UNIT-PLAN.md Field 6 (one mistake per letter). | Split C into C and D, split old D into E and F, shift old E to G, and update Field 5 wrong-answer letters and Field 7 groups. |
| s09.md:20, 95 | FIRM | pacing | Showing day 141 lacks a 40-minute arithmetic breakdown, and respond day 144 lists unlabeled numbers (`5 + 3 + 25 + 3 + 4`). | Add exact 40-minute breakdown for day 141 (set-up 5, gallery walk and class feeling sort 25, partner reflection 6, clean-up 4) and label all day 144 components in Field 7. |
| s09.md:99 | FIRM | tool-verdict | References `TOOL-ASKS.md`, which does not exist in `docs/courses/visual-arts-grades-k-to-2/`, and omits UNIT-PLAN.md rule 10 `does not exist` verdict and APPROACH.md color-accessibility line. | State `light, practice with feedback`, color names in words and numbers, and `does not exist, printed mixing strip meets every id on the paper path`, removing the broken `TOOL-ASKS.md` reference. |
| s09.md:100 | FIRM | safe-use | Omits blunt-tip scissors for day 137 paper choice and clean-up water-basin wipe-up on day 144 if group G retries brush washing. | Add `blunt-tip scissors` to supplies, `blunt-tip scissors seated (137)`, and `water-basin wipe-up on 144 if group G retries brush washing` in Field 8. |

Counts: 4 FIRM, 0 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Day list matches `days.csv` word for word (days 129 to 144, kinds, goals, codes, notes).
- Standards (`VA:Re7.1.2a`, `VA:Re7.2.2a`, `VA:Cr2.1.2a`, `VA:Cr2.2.2a`), progression rows (`va-g2-look`, `va-g2-craft`), retrieval (`va-g1-look`, `va-g1-craft` on day 130), and models carried (`look-describe-interpret`, `safe-studio`, plus tint/shade step card withdrawn day 139) align with `frame.md`, `scope-and-sequence.md`, and `arts.csv`.
- Works studied (Hiroshige 1857, Monet 1899), rights lines, unseen Curio Class sort cards, scoring guide, samples, and Goal map (14 teaching days, distinct exit/practice shapes).
- Safe-use rules copied word for word from `frame.md`; family notes in English and Spanish include work dates, outside-class permission, chosen name, no content note needed, unclaimed ids, and 18+ rule.
- Style rules: no em dashes, US spelling, "Curio Class" in full, no company/product names, under 1,600-word cap.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Split bundled error letters C and D into single-misconception letters C, D, E, F (shifting old E to G) across Fields 5, 6, and 7 (`s09.md`).
2. Added labeled 40-minute arithmetic for showing day 141 in Field 2 and respond day 144 in Field 7 (`s09.md`).
3. Replaced the broken `TOOL-ASKS.md` reference in Field 8 with the `does not exist` verdict, job/mark, and color-accessibility requirement (`s09.md`).
4. Added blunt-tip scissors (day 137) and day 144 water-basin wipe-up coverage in Field 8 (`s09.md`).
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:9": {"docs/courses/visual-arts-grades-k-to-2/s09.md": "352f96a8d8a6a863"}} -->
