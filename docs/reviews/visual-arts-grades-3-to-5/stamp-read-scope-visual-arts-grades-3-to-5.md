STATUS: PASS
Line: scope visual-arts-grades-3-to-5
Read: docs/courses/visual-arts-grades-3-to-5/frame.md, docs/courses/visual-arts-grades-3-to-5/scope-and-sequence.md, data/plans/visual-arts-grades-3-to-5/days.csv against data/plans/frames.csv, data/progressions/arts.csv, docs/agents/lenses/arts.md, docs/courses/arts/APPROACH.md

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/visual-arts-grades-3-to-5/scope-and-sequence.md:204-206 | SOFT | stale-note | "For the lead" items 1 and 3 still request updating `frame.md`'s year-end check cells and stale Lakota winter count media-arts link; both were reconciled in `frame.md` in this pass. | Mark resolved or drop in `scope-and-sequence.md` once the Scope and sequence layer opens. |

Counts: 0 FIRM, 1 SOFT.

Fixed in open layer (`frame.md`) before this passing read:
- Reconciled `docs/courses/visual-arts-grades-3-to-5/frame.md:282-286` (Course-level checks table) with `scope-and-sequence.md` and `days.csv` (days 51, 97, 113, 179) so year-end `Re8.1` and `Re9.1` items draw from earlier-unit works in a form the unit did not use, eliminating the contradiction with `scope-and-sequence.md` and `days.csv`.
- Removed the stale Lakota winter count link to `media arts 3 to 5 unit 12` on `frame.md:267` and `frame.md:330` and updated pre-scope wording on `frame.md:3`.

Checked:
- `docs/courses/visual-arts-grades-3-to-5/frame.md` (340 lines), `docs/courses/visual-arts-grades-3-to-5/scope-and-sequence.md` (208 lines), and `data/plans/visual-arts-grades-3-to-5/days.csv` (192 day rows, 3 years x 64 days, contiguous 1 to 192, 0 gaps).
- Progression alignment: all 24 skills (`va-g3-*`, `va-g4-*`, `va-g5-*`) and all 45 NCAS Visual Arts grades 3 to 5 standards (15 G3, 15 G4, 15 G5) are owned across units 1 to 12 in `frame.md`, `scope-and-sequence.md`, and `days.csv`.
- `Cn10` invented or public option rule (`docs/agents/lenses/arts.md`): verified in unit 3 (`VA:Cn10.1.3a`, school-grounds observation walk; no home mapped), unit 8 (`VA:Cn10.1.4a`, public or invented tradition marked the same), and unit 11 (`VA:Cn10.1.5a`, public or invented place marked the same), plus units 6 and 10.
- Four artistic processes, works diversity (Africa, Asia, Europe, Americas, Native American makers, living makers), safety controls (non-toxic supplies, adult-only blades, no heat source, no powdered clay/dry pigment/spray, pointed scissors gated behind Year 4 tool check, hand washing), sensitivity notes, cross-subject leans (`ela:SL.3.1`, `math:4.G.A.3`), seams from K to 2 and to 6 to 8, and shorter-path / once-a-week plans verified.
- Calendar, staleness, and house style: `scripts/stale.py check` and `scripts/frame.py calendar` report 0 errors; 0 em dashes, 0 "Curio" alone, 0 UK spellings, 0 product or company names.

Not checked:
- External source URLs and unit plans or day files (not yet written at Layer 2).

<!-- read-hashes {"frame:visual-arts-grades-3-to-5": {"docs/courses/visual-arts-grades-3-to-5/frame.md": "5276b0acffb13163"}, "ss:visual-arts-grades-3-to-5": {"data/plans/visual-arts-grades-3-to-5/days.csv": "f81636022ea09ed7", "docs/courses/visual-arts-grades-3-to-5/scope-and-sequence.md": "9b714b4671b6eaf2"}} -->
