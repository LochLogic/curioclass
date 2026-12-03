STATUS: PASS
Line: prog arts-and-music 9,10,11,12 da
Read: data/progressions/arts.csv (lines 309-311, 321-323, 333-335, 345-347, 357-359, 369-371, 381-383, 393-399; 28 rows) | All 28 grades 9 through 12 Dance (Levels 1 to 3 plus optional Level 4 capstone) rows were checked against `data/standards/ncas-performance-standards.txt`, `data/progressions/physical-education.csv`, `data/progressions/health.csv`, `assumes`/`hands_on` handoffs, `model_in`/`model_out` continuity, age-appropriateness, safety, recording and 18+ consent rules, sensitive-ground and cultural notes, assessability, and AGENTS.md writing rules. All 63 high school NCAS Dance standards (`I`, `II`, `III`) are uniquely owned across grades 9 to 11, grade 12 capstone rows properly mark re-applied Level 3 ids with `~` and have empty `hands_on`, both cross-subject links (`physical-education:g9-dance-design`, `health:g9-phw-evaluate-habits`) resolve cleanly, every 8 -> 9 -> 10 -> 11 -> 12 handoff and model chain is intact, Level 1 bridge and Level 2/3 placement notes match STANDARD.md 3.2, no-lifts/agreement-only-contact/solo-option and invented-dancer diet/body notes appear on all `elements`/`technique` rows, recording consent appears on `da-g9-technique`, 18+ self-consent and open-license concert rules appear on `da-g12-perform`, voluntary heritage naming appears on `da-g11-form`, and cultural/sacred notes appear across `ideas`, `respond`, `connect`, and grade 12 `criticism`/`connect`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/progressions/arts.csv:334 | SOFT | Recording consent parity | `da-g10-revise` mentions planning to record the whole dance with "notation or media" without repeating the recording consent and 18+ self-consent note from `da-g9-technique` (line 357) and `da-g12-perform` (line 397). | Apply the same recording and consent rules whenever media recording is chosen in the grade 10 unit plans (no progression edit needed). |

Counts: 0 FIRM, 1 SOFT.
Not checked: Grade 8 rows were checked for handoff integrity only. Course frame, scope and sequence, unit plans, sections and days are outside this progression read.

<!-- read-hashes {"prog:arts-and-music:9-12:da": {"data/progressions/arts.csv#grade=9|10|11|12&strand=da": "d252be925ad7d32b"}} -->
