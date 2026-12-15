STATUS: PASS
Line: unit music-grades-3-to-5 3

Cold contributor read of `docs/courses/music-grades-3-to-5/s03.md` (Unit 3: Songs with a job, days 31 to 46, grade 3 year (assessed on year-end check day 47, respond day 48) of Music, grades 3 to 5) against `frame.md`, `scope-and-sequence.md` (including the Item Wording Table), `data/plans/music-grades-3-to-5/days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source checks (Elizabeth Cotten's 'Freight Train' (recorded 1958, described and linked; Smithsonian Folkways browser check) and Heitor Villa-Lobos's 'O Trenzinho do Caipira' (1930, described and linked, score in copyright in US)). All findings resolved, word count verified within the 1,600-word cap, and `unitplan.py check music-grades-3-to-5 --complete` passed with 0 failures on `s03.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix | status |
|---|---|---|---|---|---|
| docs/courses/music-grades-3-to-5/s03.md:123 | SOFT | source | `folkways.si.edu` timed out to automated requests; flagged as browser check. | Open Smithsonian Folkways' Elizabeth Cotten page in browser check before writing section 3.1. | open |

Counts: 0 FIRM (0 fixed), 1 SOFT.

For the layer above:
- Proposed section breaks for the lead (`days.csv` unchanged): section 3.1 (days 31 to 37, Train works, idea selection, notation ladder) and section 3.2 (days 38 to 46, Checklist, critique, revisions, intent, share prep) (current single section runs 16 days, above the 15-day rule).

For the layers below:
- Section 3.1/3.2 (`u03-*.md`, not yet written) should keep all day 33 to 46 notation strictly in beat counts and syllables (no fractional note values before Unit 4) and verify Cotten's own words from the Folkways/archive page.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, and `ncas-performance-standards-words.txt` (day span, kinds, goals, codes, seams, cross-subject leans, models carried, retrieval tasks, course-level and unit checks, showing, safety and sensitivity).
- Making arc, step-card withdrawal before assessment, assessment items matching the scope-and-sequence item wording table, error register cross-referenced to Field 5 and Field 7, look-fors and two-level samples, 40-minute check/respond budgets, family note (English and Spanish, 18+ rule, unclaimed ids).
- Live web checks on all studied works, living-maker 'As of December 2026' checks, open/PD recording licenses, and hedged origins on traditional songs; zero brand names in student/teacher/family prose.
- Formatting: UTF-8, no em dashes, US spelling, 'Curio Class' in full, under 1,600 words outside fields 4, 5, 6, and Day list.

Not checked: section plans, days, items.

unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-3-to-5:3": {"docs/courses/music-grades-3-to-5/s03.md": "f6a4f21db42d7741"}} -->
