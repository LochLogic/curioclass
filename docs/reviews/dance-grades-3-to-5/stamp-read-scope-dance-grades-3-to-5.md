STATUS: PASS
Line: scope dance-grades-3-to-5
Read: 2026-12-02 by Antigravity (against docs/courses/dance-grades-3-to-5/frame.md, docs/courses/dance-grades-3-to-5/scope-and-sequence.md, data/plans/dance-grades-3-to-5/days.csv, data/plans/frames.csv, data/progressions/arts.csv, and docs/agents/lenses/arts.md)

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| docs/courses/dance-grades-3-to-5/frame.md:3,59-61 | SOFT | process | Line 3 still reads "Draft frame, written 2026-11-25; the scope and sequence sets the days later", and lines 59 to 61 say seven row changes are "listed for the lead" even though line 420 records they already landed in `arts.csv`. | Update the pre-scope status and landed-row phrasing on next edit of `frame.md` (no change needed now). |

Counts: 0 FIRM, 1 SOFT.

Checked:
- Course frame (`docs/courses/dance-grades-3-to-5/frame.md`, 429 lines), scope and sequence (`docs/courses/dance-grades-3-to-5/scope-and-sequence.md`, 461 lines), and day table (`data/plans/dance-grades-3-to-5/days.csv`, 192 rows) against `data/plans/frames.csv`, `data/progressions/arts.csv`, and `docs/agents/lenses/arts.md`.
- Owned skills and standards: all 24 Dance grades 3 to 5 progression rows (`da-g3-*`, `da-g4-*`, `da-g5-*`) are placed 2 per unit across 12 units; all 63 NCAS Dance 3 to 5 standards (21 per year) are placed strictly in their own grade year with full coverage in `frame.md` and `days.csv`.
- Cn10 option rule (arts lens): units 2 and 6 (`DA:Cn10.1.3a`, `4a`) explicitly offer an invented-child or story-character option marked the same; unit 10 (`DA:Cn10.1.5a`) uses feeling cards and never asks about a student's own hard times; unit 11 (`DA:Re7.1.5b`) offers style cards from five regions marked the same so no student must share their own culture.
- PE, science, health, and ELA boundaries: PE 3 to 5 motor-skill units are cleanly separated with zero double-teaching; science topics (grade 4 units 1 to 3, grade 5 unit 1) are sequenced against `calendar.csv` with explicit bridges; food-choice standards (`DA:Pr5.1.4b`, `5b`) use an invented dancer card only (never asking about a student's own diet, weight, or body); ELA leans (`SL.3.1`, `W.5.1`) carry explicit frames.
- Calendar, pacing, and shorter paths: 192 course days (64/year, 2 x 40 min/week) match `frames.csv`; all 6 course-level checks stay off core check weeks; once-a-week (32 sessions/year), 10-day-short (4 fold-in days/year), and 30-minute period paths preserve every assessed item and owned standard.
- Safety, sensitivity, access, and house style: resilient-floor rule, no lifts or weight-sharing (Pilobolus lifts and Lindy hop aerials watched only), no inverted moves, no heights on Roof Piece, spins capped at 3 slow, no forced solos, seated/one-limb/role options, zero em/en dashes, zero UK spellings, zero standalone "Curio" references, and zero stale-marker or calendar script errors.

Not checked:
- Unit plans, section plans, and individual day files for `dance-grades-3-to-5` (downstream layers, locked until frame and scope and sequence are green).

<!-- read-hashes {"frame:dance-grades-3-to-5": {"docs/courses/dance-grades-3-to-5/frame.md": "31eeef41096b92d3"}, "ss:dance-grades-3-to-5": {"data/plans/dance-grades-3-to-5/days.csv": "60f2c8b64aafae8c", "docs/courses/dance-grades-3-to-5/scope-and-sequence.md": "555e66a3679215cc"}} -->
