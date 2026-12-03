STATUS: PASS
Line: prog arts-and-music 9,10,11,12 ma
Read: data/progressions/arts.csv (lines 472-499, 28 rows) | All 28 grades 9 through 12 Media Arts (Levels 1 to 3 plus optional Level 4 capstone) rows were checked against `data/standards/ncas-performance-standards.txt`, `assumes`/`hands_on` handoffs, `model_in`/`model_out` continuity, age-appropriateness, safety, recording and 18+ self-consent rules, copyright and cultural notes, assessability, and AGENTS.md writing rules. All 54 high school NCAS Media Arts standards (`I`, `II`, `III`) are uniquely owned across grades 9 to 11, grade 12 capstone rows properly mark re-applied Level 3 ids with `~` and have empty `hands_on`, every 8 -> 9 -> 10 -> 11 -> 12 handoff and model chain is intact, Level 1 bridge and Level 2/3 placement notes match STANDARD.md 3.2, full recording/privacy/18+ self-consent rules appear across all `make`, `craft`, `present`, `society`, and grade 12 `studio`/`exhibit`/`purpose` rows, critique-of-work-not-maker appears on all `judge` rows, public-domain/open-license credit notes appear on all `society`, `sources`, and `ma-g12-purpose` rows, and cultural/sacred notes appear on `ma-g9-society`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/progressions/arts.csv:498 | SOFT | Recording consent parity | `ma-g12-criticism` allows an extended critical essay or "a short analysis piece" without repeating the recording and 18+ self-consent note from lines 496, 497 and 499. | Apply the same recording and 18+ consent rule whenever a student chooses a recorded analysis piece in the grade 12 unit plans (no progression edit needed). |

Counts: 0 FIRM, 1 SOFT.
Not checked: Grade 8 rows were checked for handoff integrity only. Course frame, scope and sequence, unit plans, sections and days are outside this progression read.

<!-- read-hashes {"prog:arts-and-music:9-12:ma": {"data/progressions/arts.csv#grade=9|10|11|12&strand=ma": "45f5e0a8c5480587"}} -->
