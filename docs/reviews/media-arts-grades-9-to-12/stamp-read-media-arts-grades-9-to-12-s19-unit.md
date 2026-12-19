STATUS: PASS
Line: unit media-arts-grades-9-to-12 19

Cold contributor read of `docs/courses/media-arts-grades-9-to-12/s19.md` (Unit 19, The series showing, Level 4, days 599 to 636) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, and `data/standards/ncas-performance-standards-words.txt`. As found, the plan had one small FIRM contradiction with `days.csv` (Field 2 Parts omitted day 635 from `MA:Pr6.1.IIIa`'s making days even though `days.csv` assigns `MA:Pr4.1.III; MA:Pr6.1.IIIa` to day 635) and one US-spelling violation (`unlabelled` on line 71). Both were fixed in `s19.md`, and `unitplan.py check` passes with 0 failures on `s19.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-9-to-12/s19.md:14 | FIRM | days-alignment | Field 2 Parts omitted day 635 from `MA:Pr6.1.IIIa`, contradicting `days.csv` (day 635 carries `MA:Pr4.1.III; MA:Pr6.1.IIIa`). | Add `635` to `MA:Pr6.1.IIIa`'s making days list. |
| docs/courses/media-arts-grades-9-to-12/s19.md:71 | SOFT | us-spelling | UK spelling `unlabelled` in Field 5 *Not yet* sample. | Change `unlabelled` to `unlabeled`. |

Counts: 1 FIRM, 1 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Agreement with frame, scope and sequence, `days.csv` (days 599 to 636, 38 days; understanding 4, fluency 2, application 24, check 3, respond 5; day 600 retrieval on `ma-g11-present`; checks on days 612, 630, 634; senior early-leaving fold-in note; Day list verbatim), and `arts.csv` (`ma-g12-exhibit`, 6 words, 1 carried model, Level 4 owns no new id and reassesses 2 Level 3 ids).
- Making/exhibition arc: four-step curation and staging sequence, Levels 1 to 3 showing archive and *Library of Congress Online Exhibitions* (public domain, checked December 2026), day 630 exhibition (10 + 25 + 5 + 5 = 45 min, optional second half day 631, nothing marked live), paper-station parity, carried models and templates withdrawn before checks.
- Assessments and goal map: every reassessed id covered on new self-directed work with 4 look-fors, two sample levels, baseline look, portfolio assembly (day 635 to 636), accommodations, and one-mistake-per-letter error register.
- Safety, sensitivity (student consent, under-18 family consent, 18+ solo decision with school rules, school-only promotion), US spelling, LF line endings, no em dashes, "Curio Class" in full, Level 4 named (never "grade 12"), word cap (1,576 <= 1,600), and `unitplan.py check`.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Added day `635` to `MA:Pr6.1.IIIa` in Field 2 Parts of `s19.md` to match `days.csv`, and changed UK spelling `unlabelled` to `unlabeled` on line 71.
unitplan.py check: 0 failures on s19.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:19": {"docs/courses/media-arts-grades-9-to-12/s19.md": "34f543329559b5b3"}} -->
