STATUS: PASS
Line: prog arts-and-music 9,10,11,12 va
Read: data/progressions/arts.csv (lines 11-13, 23-25, 35-37, 47-49, 59-61, 71-73, 83-85, 95-101; 28 rows) | All 28 grades 9 through 12 Visual Arts (Levels 1 to 3 plus optional Level 4 capstone) rows were checked against `data/standards/ncas-performance-standards.txt`, CCSS ELA (`W.11-12.1`), `assumes`/`hands_on` handoffs, `model_in`/`model_out` continuity, age-appropriateness, safety, ethics, 18+ consent and cultural notes, assessability, and AGENTS.md writing rules. All 45 high school NCAS Visual Arts standards (`I`, `II`, `III`) are uniquely owned across grades 9 to 11, grade 12 capstone rows properly mark re-applied Level 3 ids with `~` and have empty `hands_on`, every 8 -> 9 -> 10 -> 11 -> 12 handoff and model chain is intact, Level 1 bridge and Level 2/3 placement notes match STANDARD.md 3.2, hazard-sheet/ventilation safety appears on `va-g9-craft`, school-grounds permission appears on `va-g9-design`, second-adult review for sensitive subjects appears on `va-g11-design` and `va-g11-museum`, 18+ self-consent appears on `va-g12-exhibit`, and cultural/sacred notes appear on `museum` and `va-g11-look`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/progressions/arts.csv:61 | SOFT | Exhibit consent parity | `va-g11-show` mentions curating and hanging a show for an exhibit or public event without repeating the family/18+ consent note from `va-g8-show` (line 58) and `va-g12-exhibit` (line 100). | Apply the same family/18+ consent rule for any showing outside class in the grade 11 unit plans (no progression edit needed). |

Counts: 0 FIRM, 1 SOFT.
Not checked: Grade 8 rows were checked for handoff integrity only. Course frame, scope and sequence, unit plans, sections and days are outside this progression read.

<!-- read-hashes {"prog:arts-and-music:9-12:va": {"data/progressions/arts.csv#grade=9|10|11|12&strand=va": "87bf5654ef49d1b6"}} -->
