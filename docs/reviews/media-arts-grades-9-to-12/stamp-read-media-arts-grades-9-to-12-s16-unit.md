STATUS: PASS
Line: unit media-arts-grades-9-to-12 16

Cold contributor read of `docs/courses/media-arts-grades-9-to-12/s16.md` (Unit 16, The proposal and the series, Level 4, days 481 to 528) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, and `data/standards/ncas-performance-standards-words.txt`. As found, the plan failed on two FIRM issues: word count outside fields 4, 5, 6 and the day list (1,731 words against the 1,600-word cap) and a day 527 timing contradiction where six 4-minute group table walk-throughs (24 min) were placed inside a 16-minute window remaining after half-class showings. Both FIRM issues and two minor SOFT alignments were fixed in `s16.md`, and `unitplan.py check` now passes with 0 failures on `s16.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-9-to-12/s16.md:- | FIRM | word-cap | 1,731 words outside fields 4, 5, 6 and the day list exceed the 1,600-word cap (`unitplan.py check` FAIL). | Trim repetition cleanly in Fields 2, 7, 8, 9 and 10 while keeping plain full sentences and all required facts, rights lines, living-maker dates, and safety/sensitivity rules (now under 1,600 words). |
| docs/courses/media-arts-grades-9-to-12/s16.md:21,66,75 | FIRM | time-arithmetic | Field 5 day 527 item lists 4-minute table walk-throughs for six groups (24 min) while Field 2 Showing and Field 5 The check leave only 16 min after set-up (5), 15 student showings at 75 sec (19), and clean-up (5) (5 + 19 + 24 + 5 = 53 > 45 min). | Clarify in Field 2 Showing and Field 5 (item 527 and The check) that the six group log walk-throughs split evenly across days 526 and 527 (three groups at 4 min = 12 min plus 4 min self-check = 16 min per day, totaling 45 min each day). |
| docs/courses/media-arts-grades-9-to-12/s16.md:133 | SOFT | clarity | Checkpoint respond day 494 has no portfolio reflection, so its 7-minute block was unnamed. | Specify "goal-setting (day 494) or portfolio reflection (day 528) 7". |
| docs/courses/media-arts-grades-9-to-12/s16.md:21,142-143 | SOFT | policy-wording | 18+ self-consent line omitted "school rules apply". | Add "school rules apply" (and "aplican reglas escolares") on the edited lines. |

Counts: 2 FIRM, 2 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Agreement with frame, scope and sequence, `days.csv` (days 481 to 528, 48 days; understanding 5, fluency 4, application 29, check 3, respond 7; day 482 retrieval on `ma-g11-ideas`, `ma-g11-make`, `ma-g11-craft`; checks on days 493, 526, 527; Day list verbatim), and `arts.csv` (`ma-g12-studio`, 6 words, 3 carried models, Level 4 owns no new id and reassesses 4 Level 3 ids).
- Making arc: four-step series technique, three revisited works with verified rights lines and "as of December 2026" living-maker dates plus student-chosen works, showing in two halves with 45-minute arithmetic and paper-path parity, step cards and carried models withdrawn before checks.
- Assessments and goal map: every reassessed id covered on new self-directed work with 4 look-fors, two sample levels, baseline look, portfolio piece, accommodations, and one-mistake-per-letter error register.
- Safety, sensitivity, US spelling, LF line endings, no em dashes, "Curio Class" in full, Level 4 named (never "grade 12"), and `unitplan.py check`.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Trimmed repetition across Fields 2, 7, 8, 9 and 10 of `s16.md` to bring the counted word total under the 1,600-word cap while keeping all required facts and rules.
2. Resolved the day 527 timing contradiction in Field 2 Showing and Field 5 (item 527 and The check) by splitting the six 4-minute group log walk-throughs across days 526 and 527 (three groups = 12 min plus 4 min self-check per day, 45 min total each day), and applied the two one-line SOFT alignments on edited lines.
unitplan.py check: 0 failures on s16.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:16": {"docs/courses/media-arts-grades-9-to-12/s16.md": "709a107a5c47f5c6"}} -->
