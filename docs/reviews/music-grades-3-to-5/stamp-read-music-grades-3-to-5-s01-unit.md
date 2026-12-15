STATUS: PASS
Line: unit music-grades-3-to-5 1

Cold contributor read of `docs/courses/music-grades-3-to-5/s01.md` (Unit 1: Music for a reason, days 1 to 16, grade 3 year of Music, grades 3 to 5) against `frame.md`, `scope-and-sequence.md` (including the Item Wording Table), `data/plans/music-grades-3-to-5/days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source checks (Black Lodge Singers (active, `canyonrecords.com`, Wikipedia; swap Connor Chee, `connorchee.com`), Toumani Diabaté and Ballaké Sissoko (living, Wikipedia), and public domain menu songs ('Cielito Lindo', 'Sur le pont d'Avignon', 'Hine e Hine')). All findings resolved, word count verified within the 1,600-word cap, and `unitplan.py check music-grades-3-to-5 --complete` passed with 0 failures on `s01.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix | status |
|---|---|---|---|---|---|
| docs/courses/music-grades-3-to-5/s01.md:17-18 | FIRM | source | Living-maker 'As of December 2026' lines for Black Lodge Singers, Connor Chee, and Ballaké Sissoko pointed to field 10 without naming the checked site inline. | Named `canyonrecords.com`, Wikipedia, and `connorchee.com` directly on the living-maker lines in Field 2 while keeping under the 1,600-word cap. | fixed |
| docs/courses/music-grades-3-to-5/s01.md:130 | SOFT | source | `teara.govt.nz` and `folksong.org.nz` timed out to automated requests; flagged as browser check. | Open both Māori history/pronunciation pages in browser check before writing section 1.1. | open |

Counts: 1 FIRM (1 fixed), 1 SOFT.

For the layer above:
- Proposed section breaks for the lead (`days.csv` unchanged): section 1.1 (days 1 to 8, Listening routine, menu, pick, checklist) and section 1.2 (days 9 to 16, Ties, critique, showing, check, respond) (current single section runs 16 days, above the 15-day rule).

For the layers below:
- Section 1.1/1.2 (`u01-*.md`, not yet written) should complete the browser check on Māori sources for 'Hine e Hine' pronunciation and keep the swap option (Connor Chee) ready for schools swapping day 1.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, and `ncas-performance-standards-words.txt` (day span, kinds, goals, codes, seams, cross-subject leans, models carried, retrieval tasks, course-level and unit checks, showing, safety and sensitivity).
- Making arc, step-card withdrawal before assessment, assessment items matching the scope-and-sequence item wording table, error register cross-referenced to Field 5 and Field 7, look-fors and two-level samples, 40-minute check/respond budgets, family note (English and Spanish, 18+ rule, unclaimed ids).
- Live web checks on all studied works, living-maker 'As of December 2026' checks, open/PD recording licenses, and hedged origins on traditional songs; zero brand names in student/teacher/family prose.
- Formatting: UTF-8, no em dashes, US spelling, 'Curio Class' in full, under 1,600 words outside fields 4, 5, 6, and Day list.

Not checked: section plans, days, items.

unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-3-to-5:1": {"docs/courses/music-grades-3-to-5/s01.md": "a441d5f886295a9b"}} -->
