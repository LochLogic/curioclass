STATUS: PASS
Line: unit media-arts-grades-9-to-12 17

Cold contributor read of `docs/courses/media-arts-grades-9-to-12/s17.md` (Unit 17, Reading the field, Level 4, days 529 to 556) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, and `data/standards/ncas-performance-standards-words.txt`. As found, the plan failed on one FIRM issue: word count outside fields 4, 5, 6 and the day list (1,676 words against the 1,600-word cap). All alignment with the layers above, works and rights lines, 45-minute arithmetic for the four defended-talk check days (groups of 8, 8, 8 and 6), paper-reel parity, look-fors and two sample levels, and sensitivity controls held. After trimming repetition cleanly in `s17.md` (and aligning two minor SOFT lines while editing), `unitplan.py check` passes with 0 failures on `s17.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-9-to-12/s17.md:- | FIRM | word-cap | 1,676 words outside fields 4, 5, 6 and the day list exceed the 1,600-word cap (`unitplan.py check` FAIL). | Trim repetition cleanly in Fields 2, 8 (removing studio-only charcoal/filming-in-pairs boilerplate not used in Unit 17 while keeping all relevant screen, flash, headphone, cord, consent, and device rules), 9 and 10 (now under 1,600 words). |
| docs/courses/media-arts-grades-9-to-12/s17.md:20 | SOFT | consistency | Field 2 Showing wrote `self-check and clean-up 5 (40 of 45 min)` while Field 5 The check wrote `self-check 5, clean-up 5` (45 min). | Align Field 2 Showing to `self-check 5, clean-up 5 (45 min)`. |
| docs/courses/media-arts-grades-9-to-12/s17.md:20,137-138 | SOFT | policy-wording | 18+ self-consent line omitted "school rules apply". | Add "school rules apply" (and "aplican reglas escolares") on the edited lines. |

Counts: 1 FIRM, 2 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Agreement with frame, scope and sequence, `days.csv` (days 529 to 556, 28 days; understanding 6, fluency 4, application 11, check 5, respond 2; day 530 retrieval on `ma-g11-read`, `ma-g11-judge`; checks on days 539 and 552 to 555; Day list verbatim), and `arts.csv` (`ma-g12-criticism`, 6 words, 2 carried models, Level 4 owns no new id and reassesses 3 Level 3 ids).
- Making/criticism arc: four-step comparative criticism sequence, Romero's *TV Indians* (living as of December 2026) and Du Bois/Calloway 1900 Paris Exposition (public domain) with rights lines plus 3 to 4 teacher-cleared student works, defended talks with 30-second evidence reel (paper stills equal to device reel) fitting 45 minutes across 8, 8, 8 and 6 students, carried models and cards withdrawn before checks.
- Assessments and goal map: every reassessed id covered on new self-directed work with 4 look-fors, two sample levels, baseline look, portfolio piece, accommodations, and one-mistake-per-letter error register.
- Safety, sensitivity (including content note rule for cleared works), US spelling, LF line endings, no em dashes, "Curio Class" in full, Level 4 named (never "grade 12"), and `unitplan.py check`.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Trimmed repetition across Fields 2, 8, 9 and 10 of `s17.md` to bring the counted word total under the 1,600-word cap while keeping plain full sentences and all required facts and rules, and applied the two one-line SOFT alignments on edited lines.
unitplan.py check: 0 failures on s17.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:17": {"docs/courses/media-arts-grades-9-to-12/s17.md": "c856b32fbe5f9c69"}} -->
