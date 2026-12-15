STATUS: PASS
Line: unit music-grades-3-to-5 12

Cold contributor read of `docs/courses/music-grades-3-to-5/s12.md` (Unit 12: Our band-year concert, days 177 to 192, grade 5 year (reading check day 189, concert check day 191, respond day 192) of Music, grades 3 to 5) against `frame.md`, `scope-and-sequence.md` (including the Item Wording Table), `data/plans/music-grades-3-to-5/days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source checks (Simón Bolívar Symphony Orchestra of Venezuela led by Gustavo Dudamel (living and active on `gustavodudamel.com`) performing Alberto Ginastera's 'Danza final: Malambo' (1941; 2007 BBC Proms on `bbc.co.uk/proms`, score in copyright, described and linked) and Unit 9's chosen public domain song in a Curio Class two-part I-V arrangement). All findings resolved, word count verified within the 1,600-word cap, and `unitplan.py check music-grades-3-to-5 --complete` passed with 0 failures on `s12.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix | status |
|---|---|---|---|---|---|
| docs/courses/music-grades-3-to-5/s12.md:17 | FIRM | source | Living-conductor 'As of December 2026' line for Gustavo Dudamel pointed to field 10 without naming `gustavodudamel.com` inline. | Named `gustavodudamel.com` directly on Dudamel's 'As of December 2026' line in Field 2. | fixed |

Counts: 1 FIRM (1 fixed), 0 SOFT.

For the layer above:
- Proposed section breaks for the lead (`days.csv` unchanged): section 12.1 (days 177 to 184, Style, standard notation, mixed values, takes 1 and 2) and section 12.2 (days 185 to 192, Rehearsal, take 3, dress run, checks, respond) (current single section runs 16 days, above the 15-day rule).

For the layers below:
- Section 12.1/12.2 (`u12-*.md`, not yet written) must keep days 179 to 182 in whole and half beats (`4.NF.B.3`) before introducing mixed bar fractions on day 183 (week 28, after math grade 5 Unit 9), score day 189's kept score for timing/pitch plus written card for harmony/form (`MU:Pr4.2.5a`), and verify three dated takes across weeks 27 to 30 (`MU:Pr5.1.5b`).

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, and `ncas-performance-standards-words.txt` (day span, kinds, goals, codes, seams, cross-subject leans, models carried, retrieval tasks, course-level and unit checks, showing, safety and sensitivity).
- Making arc, step-card withdrawal before assessment, assessment items matching the scope-and-sequence item wording table, error register cross-referenced to Field 5 and Field 7, look-fors and two-level samples, 40-minute check/respond budgets, family note (English and Spanish, 18+ rule, unclaimed ids).
- Live web checks on all studied works, living-maker 'As of December 2026' checks, open/PD recording licenses, and hedged origins on traditional songs; zero brand names in student/teacher/family prose.
- Formatting: UTF-8, no em dashes, US spelling, 'Curio Class' in full, under 1,600 words outside fields 4, 5, 6, and Day list.

Not checked: section plans, days, items.

unitplan.py check: 0 failures on s12.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-3-to-5:12": {"docs/courses/music-grades-3-to-5/s12.md": "b327cdf2f4ee4eca"}} -->
