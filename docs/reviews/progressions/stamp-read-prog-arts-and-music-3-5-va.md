STATUS: PASS
Line: prog arts-and-music 3,4,5 va
Read: data/progressions/arts.csv (lines 5-7, 17-19, 29-31, 41-43, 53-55, 65-67, 77-79, 89-91; 24 rows) | All 24 grades 3 through 5 Visual Arts rows were checked against `data/standards/ncas-performance-standards.txt`, CCSS math (`4.G.A.3`) and ELA (`SL.3.1`), `assumes`/`hands_on` handoffs, `model_in`/`model_out` continuity, age-appropriateness, safety and cultural notes, assessability, and AGENTS.md writing rules. All 45 grade 3-5 NCAS Visual Arts standards are uniquely owned (with `VA:Cn10.1.4a` owned and addressed on `va-g4-museum`), every 2 -> 3 -> 4 -> 5 -> 6 handoff and model chain is intact, sharp-tool safe-handling check appears on `va-g4-craft`, non-neatness craft scoring appears on `va-g5-craft`, and cultural/sacred teacher notes appear on all three `museum` rows and `va-g5-look`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/progressions/arts.csv:53 | SOFT | Online-sharing privacy parity | `va-g3-show` lists "a class web page" as one possible show space without repeating the family-consent and no-faces/names rule that appears on `va-g7-craft` and `va-g8-show`. | Apply family consent and no-faces/names rules whenever a class web page is used in the grade 3 unit plans (no progression edit needed). |

Counts: 0 FIRM, 1 SOFT.
Not checked: Grade 2 and grade 6 rows were checked for handoff integrity only. Course frame, scope and sequence, unit plans, sections and days are outside this progression read.

<!-- read-hashes {"prog:arts-and-music:3-5:va": {"data/progressions/arts.csv#grade=3|4|5&strand=va": "58ce50de340b99f6"}} -->
