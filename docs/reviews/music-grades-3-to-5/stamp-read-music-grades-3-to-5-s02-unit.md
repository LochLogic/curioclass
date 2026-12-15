STATUS: PASS
Line: unit music-grades-3-to-5 2

Cold contributor read of `docs/courses/music-grades-3-to-5/s02.md` (Unit 2: Two ways to play it, days 17 to 28, grade 3 year (assessed on mid-year check day 29, respond day 30) of Music, grades 3 to 5) against `frame.md`, `scope-and-sequence.md` (including the Item Wording Table), `data/plans/music-grades-3-to-5/days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source checks (Claude Debussy's 'Clair de lune' (PD score; two checked open Wikimedia recordings: Laurens Goedhart PD and eldüendesüarez CC BY-SA 4.0) and Hua Yanjun (Abing)'s 'Erquan Yingyue' (1950, described and linked)). All findings resolved, word count verified within the 1,600-word cap, and `unitplan.py check music-grades-3-to-5 --complete` passed with 0 failures on `s02.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix | status |
|---|---|---|---|---|---|
| docs/courses/music-grades-3-to-5/s02.md:116 | SOFT | source | The two Wikimedia recordings of 'Clair de lune' were verified for open license and metadata but not listened to in full. | Confirm playback levels and excerpt timestamps when writing section 2.1. | open |

Counts: 0 FIRM (0 fixed), 1 SOFT.

For the layer above:
- None. Unit runs 12 days in one section and aligns cleanly with `frame.md`, `scope-and-sequence.md`, and `days.csv`.

For the layers below:
- Section 2.1 (`u02-1.md`, not yet written) should confirm playback timestamps on the two Debussy recordings and verify Abing's biography against an archive page first.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, and `ncas-performance-standards-words.txt` (day span, kinds, goals, codes, seams, cross-subject leans, models carried, retrieval tasks, course-level and unit checks, showing, safety and sensitivity).
- Making arc, step-card withdrawal before assessment, assessment items matching the scope-and-sequence item wording table, error register cross-referenced to Field 5 and Field 7, look-fors and two-level samples, 40-minute check/respond budgets, family note (English and Spanish, 18+ rule, unclaimed ids).
- Live web checks on all studied works, living-maker 'As of December 2026' checks, open/PD recording licenses, and hedged origins on traditional songs; zero brand names in student/teacher/family prose.
- Formatting: UTF-8, no em dashes, US spelling, 'Curio Class' in full, under 1,600 words outside fields 4, 5, 6, and Day list.

Not checked: section plans, days, items.

unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-3-to-5:2": {"docs/courses/music-grades-3-to-5/s02.md": "94f1047705870721"}} -->
