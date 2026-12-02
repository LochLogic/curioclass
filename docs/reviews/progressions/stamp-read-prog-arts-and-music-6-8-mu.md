STATUS: PASS
Line: prog arts-and-music 6,7,8 mu
Read: data/progressions/arts.csv (lines 150-173, 24 rows) | All 24 grades 6 through 8 Music rows were checked against `data/standards/ncas-performance-standards.txt`, `data/standards/ccss-ela-standards.txt`, `assumes`/`hands_on` handoffs, `model_in`/`model_out` continuity, age-appropriateness, safety and cultural notes, assessability, and AGENTS.md writing rules. All 59 grade 6-8 NCAS Music standards are uniquely owned, both cross-subject links (`ela:SL.6.1`, `ela:W.8.1`) are valid, every 5 -> 6 -> 7 -> 8 -> 9 handoff and model chain is intact (including `mu-g8-invent` handing off cleanly to Level 1 HS Composition and Theory per STANDARD.md 3.3), sensitive-ground opt-outs appear on all three `choose` rows, and cultural/sacred teacher notes appear on all `read`, `respond`, and `mu-g8-perform` rows.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/progressions/arts.csv:155,163,171 | SOFT | Performance opt-out parity | Grades K and 3-5 `perform` rows explicitly note that a group, doubled or recorded option is always offered so no student is forced to perform solo, while grades 6-8 `perform` rows omit that reminder. | Keep the solo, group or recorded performance option explicit in the grades 6-8 course frame and unit plans (no progression edit needed). |

Counts: 0 FIRM, 1 SOFT.
Not checked: Grade 5 and grade 9 rows were checked for handoff integrity only. Course frame, scope and sequence, unit plans, sections and days are outside this progression read.

<!-- read-hashes {"prog:arts-and-music:6-8:mu": {"data/progressions/arts.csv#grade=6|7|8&strand=mu": "a2c7105c5360346f"}} -->
