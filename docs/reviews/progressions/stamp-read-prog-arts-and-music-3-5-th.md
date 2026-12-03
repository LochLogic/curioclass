STATUS: PASS
Line: prog arts-and-music 3,4,5 th
Read: 2026-12-02 by Antigravity (against data/progressions/arts.csv, data/standards/ncas-performance-standards.txt, and data/standards/ccss-ela.txt)

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| data/progressions/arts.csv:232 | SOFT | safety | `th-g4-show` offers "records a take" as an access alternative without repeating the family-consent note for student recordings. | Carry the recording family-consent note into the Theater grades 3 to 5 course frame and unit plans (no change needed to `arts.csv` now). |

Counts: 0 FIRM, 1 SOFT.

Checked:
- All 24 rows in `data/progressions/arts.csv` (lines 223 to 246) covering grades 3, 4, and 5 in strand `th` (8 rows per grade: `imagine`, `show`, `actor`, `design`, `story`, `world`, `notice`, `judge`).
- Standards coverage: every NCAS Theater code listed in grades 3 to 5 exists verbatim in `data/standards/ncas-performance-standards.txt`, has no duplicates, and leaves zero grades 3 to 5 NCAS Theater performance standards unowned.
- Cross-subject links: `ela:RL.3.3`, `ela:SL.4.4`, and `ela:RL.5.3` all exist in `data/standards/ccss-ela.txt` and match the paired skills.
- Ladder and model continuity: every `assumes`/`hands_on` link from grade 2 into grade 3, across grades 3 to 5, and into grade 6 is reciprocal with zero broken IDs; every `model_in` is satisfied by its upstream `model_out`.
- Safety, cultural care, and opt-outs: no real weapons, contact, accent, or stereotype (`th-g3-imagine`); no bright or flashing lights and sharp-tool check (`th-g4-design`); gentle optional breath and stance (`th-g5-notice`); critique of work not maker (`th-g3-judge`); describe-ask-suggest critique and non-performing job or recorded take (`th-g4-show`); cultural and sacred-work notes on `story` and `world`.
- House style: zero em dashes, zero en dashes, zero standalone "Curio" references, US spelling throughout, and no product or company names.

Not checked:
- Course frame, scope and sequence, unit plans, sections, and days for `theater-grades-3-to-5` (downstream layers, locked until this progression layer is green).

<!-- read-hashes {"prog:arts-and-music:3-5:th": {"data/progressions/arts.csv#grade=3|4|5&strand=th": "754a92481ab5be69"}} -->
