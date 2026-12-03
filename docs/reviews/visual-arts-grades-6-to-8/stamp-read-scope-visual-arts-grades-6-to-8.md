STATUS: PASS
Line: scope visual-arts-grades-6-to-8
Read: docs/courses/visual-arts-grades-6-to-8/frame.md, docs/courses/visual-arts-grades-6-to-8/scope-and-sequence.md, data/plans/visual-arts-grades-6-to-8/days.csv against data/plans/frames.csv, data/progressions/arts.csv, docs/agents/lenses/arts.md, docs/courses/arts/APPROACH.md

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/visual-arts-grades-6-to-8/scope-and-sequence.md:86 | SOFT | factual-drift | Unit 5 leave-out note still says "the Benin plaques include objects made for royal ancestral altars" while `frame.md` (lines 131 and 274) was updated to "made for the royal palace". | Update `scope-and-sequence.md:86` to match `frame.md` ("made for the royal palace") once the Scope and sequence layer opens. |

Counts: 0 FIRM, 1 SOFT.

Fixed in open layer (`frame.md`) before this passing read:
- Kept "Curio Class" on one line at `docs/courses/visual-arts-grades-6-to-8/frame.md:189-190` to clear the `lint-visual-arts-grades-6-to-8` style failure, and updated pre-scope wording on `frame.md:3`.

Checked:
- `docs/courses/visual-arts-grades-6-to-8/frame.md` (349 lines), `docs/courses/visual-arts-grades-6-to-8/scope-and-sequence.md` (224 lines), and `data/plans/visual-arts-grades-6-to-8/days.csv` (192 day rows, 3 years x 64 days, contiguous 1 to 192, 0 gaps).
- Progression alignment: all 24 skills (`va-g6-*`, `va-g7-*`, `va-g8-*`) and all 45 NCAS Visual Arts grades 6 to 8 standards (15 G6, 15 G7, 15 G8) are owned across units 1 to 12 in both `frame.md` and `days.csv`.
- `Cn10` invented or public option rule (`docs/agents/lenses/arts.md`): verified in unit 3 (`VA:Cn10.1.6a`, public or invented ideas marked the same), unit 7 (`VA:Cn10.1.7a`, public places/pages with public or invented option marked the same), and unit 11 (`VA:Cn10.1.8a`, shared school/class/club or invented group), plus unit 2 (`VA:Cr1.2.6a`).
- Four artistic processes, works diversity (Africa, Asia, Europe, Americas, Native American makers in every year, living makers in every year), safety controls (non-toxic supplies, adult-only blades, no heat source, water-based inks/no solvents or aerosols, charcoal/pastel dust wiped with damp cloth and pencil option for asthma, hand washing), sensitivity notes, cross-subject leans (`social-studies:ss6-paleolithic-neolithic`, `ela:W.6.1`, `math:7.G.A.1`, `ela:W.8.1`), seams from 3 to 5 and to 9 to 12, Course-level checks alignment, and shorter-path / once-a-week / rotation plans verified.
- Calendar, staleness, and house style: `scripts/stale.py check` and `scripts/frame.py calendar` report 0 errors; 0 em dashes, 0 "Curio" alone, 0 UK spellings, 0 product or company names.

Not checked:
- External source URLs and unit plans or day files (not yet written at Layer 2).

<!-- read-hashes {"frame:visual-arts-grades-6-to-8": {"docs/courses/visual-arts-grades-6-to-8/frame.md": "5652cf62e16e25b6"}, "ss:visual-arts-grades-6-to-8": {"data/plans/visual-arts-grades-6-to-8/days.csv": "700f13da8c0a009e", "docs/courses/visual-arts-grades-6-to-8/scope-and-sequence.md": "c8dec2b93f419fce"}} -->
