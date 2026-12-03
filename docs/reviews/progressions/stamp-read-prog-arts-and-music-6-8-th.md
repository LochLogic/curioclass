STATUS: PASS
Line: prog arts-and-music 6,7,8 th
Read: 2026-12-02 by Antigravity (against data/progressions/arts.csv, data/standards/ncas-performance-standards.txt, and data/standards/ccss-ela.txt)

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| data/progressions/arts.csv:264 | SOFT | safety | `th-g8-show` mentions "a recorded take" as an access alternative without repeating the family-consent note for student recordings. | Carry the recording family-consent note into the Theater grades 6 to 8 course frame and unit plans (no change needed to `arts.csv` now). |

Counts: 0 FIRM, 1 SOFT.

Checked:
- All 24 rows in `data/progressions/arts.csv` (lines 247 to 270) covering grades 6, 7, and 8 in strand `th` (8 rows per grade: `imagine`, `show`, `actor`, `design`, `story`, `world`, `notice`, `judge`).
- Standards coverage: every NCAS Theater code listed in grades 6 to 8 exists verbatim in `data/standards/ncas-performance-standards.txt`, has no duplicates, and leaves zero grades 6 to 8 NCAS Theater performance standards unowned.
- Cross-subject links: `ela:SL.6.4`, `ela:W.6.1`, `ela:RL.7.3`, `ela:SL.8.4`, and `ela:W.8.1` all exist in `data/standards/ccss-ela.txt` and match the paired skills.
- Ladder and model continuity: every `assumes`/`hands_on` link from grade 5 into grade 6, across grades 6 to 8, and into grade 9 is reciprocal with zero broken IDs; every `model_in` is satisfied by its upstream `model_out`.
- Safety, cultural care, and opt-outs: no accent or stereotype (`th-g6-actor`); public-domain, open-license, or student-written scripts and optional recorded take (`th-g8-show`); cultural and sacred-work notes on `story` and `world`; invented-viewer opt-outs on `notice` (`th-g6-notice`, `th-g7-notice`, `th-g8-notice`).
- House style: zero em dashes, zero en dashes, zero standalone "Curio" references, US spelling throughout, and no product or company names.

Not checked:
- Course frame, scope and sequence, unit plans, sections, and days for `theater-grades-6-to-8` (downstream layers, locked until this progression layer is green).

<!-- read-hashes {"prog:arts-and-music:6-8:th": {"data/progressions/arts.csv#grade=6|7|8&strand=th": "c7410c77e8c60d80"}} -->
