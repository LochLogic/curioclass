STATUS: PASS
Line: unit music-grades-3-to-5 8

Cold contributor read of `docs/courses/music-grades-3-to-5/s08.md` (Unit 8: Fit for the genre, days 113 to 128, grade 4 year (reading check day 125, concert check day 127, respond day 128) of Music, grades 3 to 5) against `frame.md`, `scope-and-sequence.md` (including the Item Wording Table), `data/plans/music-grades-3-to-5/days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source checks (Silkroad Ensemble's 'Blue Little Flower' from *Silk Road Journeys: When Strangers Meet* (2001; active on `silkroad.org`, described and linked) and Unit 5's chosen public domain song in a Curio Class two-part arrangement). All findings resolved, word count verified within the 1,600-word cap, and `unitplan.py check music-grades-3-to-5 --complete` passed with 0 failures on `s08.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix | status |
|---|---|---|---|---|---|
| docs/courses/music-grades-3-to-5/s08.md:15 | SOFT | alignment | Time signatures on day 115 must explicitly remain 'beats a bar, not fractions' per `days.csv`. | Keep that explicit caution in section 8.1's teacher notes and reading cards. | open |

Counts: 0 FIRM (0 fixed), 1 SOFT.

For the layer above:
- Proposed section breaks for the lead (`days.csv` unchanged): section 8.1 (days 113 to 120, Genre setting, score reading, solo and group takes) and section 8.2 (days 121 to 128, Rehearsal, dress run, reading and concert checks, respond) (current single section runs 16 days, above the 15-day rule).

For the layers below:
- Section 8.1/8.2 (`u08-*.md`, not yet written) should keep time signatures explicitly framed as beats a bar (never fractions), provide equal solo/doubled and group parts on day 120 and 127, and ensure day 125's card covers both social and cultural setting.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, and `ncas-performance-standards-words.txt` (day span, kinds, goals, codes, seams, cross-subject leans, models carried, retrieval tasks, course-level and unit checks, showing, safety and sensitivity).
- Making arc, step-card withdrawal before assessment, assessment items matching the scope-and-sequence item wording table, error register cross-referenced to Field 5 and Field 7, look-fors and two-level samples, 40-minute check/respond budgets, family note (English and Spanish, 18+ rule, unclaimed ids).
- Live web checks on all studied works, living-maker 'As of December 2026' checks, open/PD recording licenses, and hedged origins on traditional songs; zero brand names in student/teacher/family prose.
- Formatting: UTF-8, no em dashes, US spelling, 'Curio Class' in full, under 1,600 words outside fields 4, 5, 6, and Day list.

Not checked: section plans, days, items.

unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-3-to-5:8": {"docs/courses/music-grades-3-to-5/s08.md": "72e4d6b8c8241705"}} -->
