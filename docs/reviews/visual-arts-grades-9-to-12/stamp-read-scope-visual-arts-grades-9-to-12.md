STATUS: PASS
Line: scope visual-arts-grades-9-to-12
Read: docs/courses/visual-arts-grades-9-to-12/frame.md, docs/courses/visual-arts-grades-9-to-12/scope-and-sequence.md, data/plans/visual-arts-grades-9-to-12/days.csv against data/plans/frames.csv, data/progressions/arts.csv, docs/agents/lenses/arts.md, docs/courses/arts/APPROACH.md

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/visual-arts-grades-9-to-12/frame.md:3 | SOFT | stale-note | Uses pre-scope phrasing ("Draft frame, written 2026-11-25; the scope and sequence sets the days later") though `scope-and-sequence.md` and `days.csv` are written. | Update the header note on the next edit. |

Counts: 0 FIRM, 1 SOFT.

Checked:
- `docs/courses/visual-arts-grades-9-to-12/frame.md` (371 lines), `docs/courses/visual-arts-grades-9-to-12/scope-and-sequence.md` (497 lines), and `data/plans/visual-arts-grades-9-to-12/days.csv` (640 day rows, 4 levels x 160 days, contiguous 1 to 640, 0 gaps).
- Progression alignment and high school level rule (`STANDARD.md 3.2`): named by level (`Level 1` to `Level 4`), never by grade. All 28 skills (`va-g9-*`, `va-g10-*`, `va-g11-*`, `va-g12-*`) and all 45 NCAS Visual Arts high school standards (15 `.Ia`, 15 `.IIa`, 15 `.IIIa`) are owned across Levels 1 to 3 (and re-assessed on new self-directed work in Level 4) in both `frame.md` and `days.csv`.
- `Cn10` invented or public option rule (`docs/agents/lenses/arts.md`): verified in unit 4 (`VA:Cn10.1.Ia`, public school space proposal), unit 9 (`VA:Cn10.1.IIa`, checked issue list or invented case), unit 14 (`VA:Cn10.1.IIIa`, personal, invented, or public person's experience marked the same), and unit 18 (Level 4 project, public or invented audience marked the same).
- Age 18+ consent and leave-out rule (`AGENTS.md`): verified across `frame.md` (lines 141-142, 147-148, units 5, 10, 15, 18, 19) that students 18 or older receive the family note directly and make their own consent and leave-out choices, with school rules still applying.
- Course-level checks alignment across all 4 levels (mid-year week 16, year-end week 32), four artistic processes, works diversity (Africa, Americas with Native makers in every level, Asia, Europe, Oceania, living makers in every level), safety controls (non-toxic supplies, hazard cards before each material, adult-only blades, water-based media/no solvents or aerosols, damp-wipe charcoal/pastel dust, fresh-air ventilation where labeled, no heat/kiln/hot glue, adult-only hanging above head height), sensitivity notes, cross-subject leans (`ela:W.11-12.1`), seams from 6 to 8, 80-day short path, 10-days-short fold-ins, senior calendar, and two-levels-in-one-room plan verified.
- Calendar, staleness, and house style: `scripts/stale.py check` and `scripts/frame.py calendar` report 0 errors; 0 em dashes, 0 "Curio" alone, 0 UK spellings, 0 product or company names.

Not checked:
- External source URLs and unit plans or day files (not yet written at Layer 2).

<!-- read-hashes {"frame:visual-arts-grades-9-to-12": {"docs/courses/visual-arts-grades-9-to-12/frame.md": "5cb74ca7e3fb42d2"}, "ss:visual-arts-grades-9-to-12": {"data/plans/visual-arts-grades-9-to-12/days.csv": "312e4c68542e4eef", "docs/courses/visual-arts-grades-9-to-12/scope-and-sequence.md": "5c9b433a68c637f6"}} -->
