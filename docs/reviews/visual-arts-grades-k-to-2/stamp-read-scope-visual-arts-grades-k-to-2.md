STATUS: PASS
Line: scope visual-arts-grades-k-to-2
Read: docs/courses/visual-arts-grades-k-to-2/frame.md, docs/courses/visual-arts-grades-k-to-2/scope-and-sequence.md, data/plans/visual-arts-grades-k-to-2/days.csv against data/plans/frames.csv, data/progressions/arts.csv, docs/agents/lenses/arts.md, docs/courses/arts/APPROACH.md

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/visual-arts-grades-k-to-2/scope-and-sequence.md:424-434 | SOFT | stale-note | "For the lead" items 1 and 3 still request updating `frame.md`'s Course-level checks table for Collect once and dry check-day media; `frame.md` lines 231 to 235 were reconciled in this pass. | Drop or mark resolved in `scope-and-sequence.md` once the Scope and sequence layer opens. |

Counts: 0 FIRM, 1 SOFT.

Fixed in open layer (`frame.md`) before this passing read:
- Reconciled `docs/courses/visual-arts-grades-k-to-2/frame.md:231-235` (Course-level checks table) with `scope-and-sequence.md` and `days.csv` (days 51, 99, 115, 161, 179) so year-end checks follow Collect once (no re-hearing `Re8.1`/`Re9.1` inside the 10-day window) and check days use dry media only (matching line 87, no paint or clay on a check day).
- Fixed UK spelling `catalogue` to `catalog` and updated pre-scope wording on `frame.md:3`.

Checked:
- `docs/courses/visual-arts-grades-k-to-2/frame.md` (290 lines), `docs/courses/visual-arts-grades-k-to-2/scope-and-sequence.md` (434 lines), and `data/plans/visual-arts-grades-k-to-2/days.csv` (192 day rows, 3 years x 64 days, contiguous 1 to 192, 0 gaps).
- Progression alignment: all 24 skills (`va-k-*`, `va-g1-*`, `va-g2-*`) and all 45 NCAS Visual Arts K to 2 standards (15 K, 15 G1, 15 G2) are owned across units 1 to 12 in both `frame.md` and `days.csv`.
- `Cn10` invented or public option rule (`docs/agents/lenses/arts.md`): verified in unit 3 (`VA:Cn10.1.Ka`), unit 7 (`VA:Cn10.1.1a`), and unit 11 (`VA:Cn10.1.2a`), each offering an invented, story-character, or public option marked the same.
- Four artistic processes, works diversity (living makers and multiple regions/periods), safety controls (non-toxic supplies, adult-only blades, no heat source, no powdered clay/dry pigment, wheat allergy checks, hand washing), sensitivity notes, seams to grades 3 to 5, and shorter-path / once-a-week plans verified.
- Calendar, staleness, and house style: `scripts/stale.py check` and `scripts/frame.py calendar` report 0 errors; 0 em dashes, 0 "Curio" alone, 0 product or company names.

Not checked:
- External source URLs and unit plans or day files (not yet written at Layer 2).

<!-- read-hashes {"frame:visual-arts-grades-k-to-2": {"docs/courses/visual-arts-grades-k-to-2/frame.md": "99122a11471c752e"}, "ss:visual-arts-grades-k-to-2": {"data/plans/visual-arts-grades-k-to-2/days.csv": "fca386e697048ec2", "docs/courses/visual-arts-grades-k-to-2/scope-and-sequence.md": "6471f686ae412eac"}} -->
