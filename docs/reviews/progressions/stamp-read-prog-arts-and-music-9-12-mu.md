STATUS: PASS
Line: prog arts-and-music 9,10,11,12 mu
Read: data/progressions/arts.csv (lines 174-201, 28 rows) | All 28 grades 9 through 12 Music (Composition and Theory Levels 1 to 3 plus optional Level 4 capstone) rows were checked against `data/standards/ncas-performance-standards.txt`, `assumes`/`hands_on` handoffs, `model_in`/`model_out` continuity, age-appropriateness, safety, recording and 18+ consent rules, cultural notes, assessability, and AGENTS.md writing rules. All 63 HS Composition and Theory NCAS standards (`.C.I`, `.C.II`, `.C.III`) are uniquely owned across grades 9 to 11, grade 12 capstone rows properly mark re-applied Level 3 ids with `~` and have empty `hands_on`, every 8 -> 9 -> 10 -> 11 -> 12 handoff and model chain is intact, Level 1 bridge and Level 2/3 placement notes match STANDARD.md 3.2, recording/consent notes appear on all four `perform` rows (including the 18+ self-consent rule on `mu-g12-perform`), sensitive-ground opt-outs appear on all `choose`/`connect` rows, and cultural/sacred teacher notes appear on `perform`, `respond`, and `mu-g12-criticism`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/progressions/arts.csv:200 | SOFT | Recording consent parity | `mu-g12-criticism` allows written or recorded reviews, while the recording and 18+ self-consent teacher note is written on `mu-g12-perform` (line 199) and not repeated on line 200. | Apply the same recording and 18+ consent rule from `mu-g12-perform` whenever a student chooses a recorded review in the grade 12 unit plans (no progression edit needed). |

Counts: 0 FIRM, 1 SOFT.
Not checked: Grade 8 rows were checked for handoff integrity only. Course frame, scope and sequence, unit plans, sections and days are outside this progression read.

<!-- read-hashes {"prog:arts-and-music:9-12:mu": {"data/progressions/arts.csv#grade=9|10|11|12&strand=mu": "04a7cc159bb09998"}} -->
