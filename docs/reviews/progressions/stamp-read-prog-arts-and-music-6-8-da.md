STATUS: PASS
Line: prog arts-and-music 6,7,8 da
Read: data/progressions/arts.csv (lines 306-308, 318-320, 330-332, 342-344, 354-356, 366-368, 378-380, 390-392; 24 rows) | All 24 grades 6 through 8 Dance rows were checked against `data/standards/ncas-performance-standards.txt`, `data/standards/ccss-ela-standards.txt`, `data/progressions/physical-education.csv`, `data/progressions/health.csv`, `data/progressions/social-studies.csv`, `assumes`/`hands_on` handoffs, `model_in`/`model_out` continuity, age-appropriateness, safety, sensitive-ground and cultural notes, assessability, and AGENTS.md writing rules. All 63 grade 6-8 NCAS Dance standards are uniquely owned, all 7 cross-subject links (`physical-education:g6-dance-sequences`, `g7-dance-ideas`, `g8-fitness-dance-apply`, `health:g8-phw-habits-personal-community`, `social-studies:ss6-silk-roads-exchange`, `ela:SL.6.1`, `ela:W.8.1`) resolve cleanly, every 5 -> 6 -> 7 -> 8 -> 9 handoff and model chain is intact, no-lifts/agreement-only-contact/solo-option and invented-dancer diet/body notes appear on all `elements`/`technique` rows, and cultural/sacred notes appear across `ideas`, `form`, `elements`, `respond`, and `connect`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/progressions/arts.csv:343 | SOFT | Capitalization typo | The teacher note has a lowercase sentence start after a period (`...before a unit names it. no lifts;...`). | Capitalize `No lifts` the next time this row is edited (no immediate progression edit needed). |
| data/progressions/arts.csv:331 | SOFT | Recording consent parity | `da-g7-revise` mentions recording a sequence "in writing, signs or a recording" without repeating the family-consent and live-observation note. | Apply the standard family-consent and live-observation rule whenever a student chooses a recording in the grade 7 unit plans (no progression edit needed). |

Counts: 0 FIRM, 2 SOFT.
Not checked: Grade 5 and grade 9 rows were checked for handoff integrity only. Course frame, scope and sequence, unit plans, sections and days are outside this progression read.

<!-- read-hashes {"prog:arts-and-music:6-8:da": {"data/progressions/arts.csv#grade=6|7|8&strand=da": "d2aa292cef1bcb66"}} -->
