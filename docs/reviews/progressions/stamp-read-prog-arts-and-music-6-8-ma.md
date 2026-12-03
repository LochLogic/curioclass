STATUS: PASS
Line: prog arts-and-music 6,7,8 ma
Read: data/progressions/arts.csv (lines 448-471, 24 rows) | All 24 grades 6 through 8 Media Arts rows were checked against `data/standards/ncas-performance-standards.txt`, CCSS ELA (`SL.6.1`), `data/progressions/computer-science.csv` (`g8-attribution`), `assumes`/`hands_on` handoffs, `model_in`/`model_out` continuity, age-appropriateness, safety, recording/privacy, copyright and cultural notes, assessability, and AGENTS.md writing rules. All 54 grade 6-8 NCAS Media Arts standards are uniquely owned, both cross-subject links resolve cleanly, every 5 -> 6 -> 7 -> 8 -> 9 handoff and model chain is intact, full recording/privacy/family-consent rules appear across all `make`, `craft`, `present`, and `society` rows, critique-of-work-not-maker appears on all `judge` rows, public-domain/open-license credit notes appear on all `society` and `sources` rows, and cultural/sacred notes appear on `ma-g8-sources`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/progressions/arts.csv:454 | SOFT | Sensitive-ground parity | `ma-g6-society` asks students to make a short piece on how media ties to identity, history, entertainment and community without explicitly repeating a public or invented option for students who prefer not to discuss personal identity. | Keep a public or invented option explicit alongside identity topics in the grades 6-8 course frame and unit plans (no progression edit needed). |

Counts: 0 FIRM, 1 SOFT.
Not checked: Grade 5 and grade 9 rows were checked for handoff integrity only. Course frame, scope and sequence, unit plans, sections and days are outside this progression read.

<!-- read-hashes {"prog:arts-and-music:6-8:ma": {"data/progressions/arts.csv#grade=6|7|8&strand=ma": "3f6554151732e86f"}} -->
