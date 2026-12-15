STATUS: PASS
Line: unit music-grades-3-to-5 4

Cold contributor read of `docs/courses/music-grades-3-to-5/s04.md` (Unit 4: Our class concert, days 49 to 64, grade 3 year (reading check day 61, concert check day 63, respond day 64) of Music, grades 3 to 5) against `frame.md`, `scope-and-sequence.md` (including the Item Wording Table), `data/plans/music-grades-3-to-5/days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source checks (Sweet Honey in the Rock's 'Wanting Memories' (Ysaye Maria Barnwell, 1993; active as of December 2026 on `sweethoneyintherock.org`, described and linked) and the Unit 1 chosen public domain song in a Curio Class round/two-part arrangement). All findings resolved, word count verified within the 1,600-word cap, and `unitplan.py check music-grades-3-to-5 --complete` passed with 0 failures on `s04.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix | status |
|---|---|---|---|---|---|
| docs/courses/music-grades-3-to-5/s04.md:17 | FIRM | source | Living-ensemble 'As of December 2026' line for Sweet Honey in the Rock pointed to field 10 without naming `sweethoneyintherock.org` inline. | Named `sweethoneyintherock.org` directly on the 'As of December 2026' line in Field 2. | fixed |

Counts: 1 FIRM (1 fixed), 0 SOFT.

For the layer above:
- Proposed section breaks for the lead (`days.csv` unchanged): section 4.1 (days 49 to 56, Setting, form map, reading, judged take) and section 4.2 (days 57 to 64, Weak-spot practice, manners, dress run, checks, respond) (current single section runs 16 days, above the 15-day rule).

For the layers below:
- Section 4.1/4.2 (`u04-*.md`, not yet written) should ensure the day 61 unseen four-bar line has exactly two bars of picture notation and two bars of standard notation, and route day 60's class concert program through sensitivity read before printing.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, and `ncas-performance-standards-words.txt` (day span, kinds, goals, codes, seams, cross-subject leans, models carried, retrieval tasks, course-level and unit checks, showing, safety and sensitivity).
- Making arc, step-card withdrawal before assessment, assessment items matching the scope-and-sequence item wording table, error register cross-referenced to Field 5 and Field 7, look-fors and two-level samples, 40-minute check/respond budgets, family note (English and Spanish, 18+ rule, unclaimed ids).
- Live web checks on all studied works, living-maker 'As of December 2026' checks, open/PD recording licenses, and hedged origins on traditional songs; zero brand names in student/teacher/family prose.
- Formatting: UTF-8, no em dashes, US spelling, 'Curio Class' in full, under 1,600 words outside fields 4, 5, 6, and Day list.

Not checked: section plans, days, items.

unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-3-to-5:4": {"docs/courses/music-grades-3-to-5/s04.md": "653d91b8b0782b05"}} -->
