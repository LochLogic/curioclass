STATUS: PASS
Line: prog arts-and-music K,1,2 th
Read: 2026-12-02 by Antigravity (against data/progressions/arts.csv, data/standards/ncas-performance-standards.txt, and data/standards/ccss-ela.txt)

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| data/progressions/arts.csv:217 | SOFT | safety | `th-g2-show` offers "a recorded version" as an access alternative without repeating the family-consent note for student recordings. | Carry the recording family-consent note into the Theater grades K to 2 course frame and unit plans (no change needed to `arts.csv` now). |

Counts: 0 FIRM, 1 SOFT.

Checked:
- All 21 rows in `data/progressions/arts.csv` (lines 202 to 222) covering grades K, 1, and 2 in strand `th` (7 rows per grade: `imagine`, `show`, `actor`, `design`, `story`, `world`, `notice`; `judge` splits off starting in grade 3).
- Standards coverage: every NCAS Theater code listed in grades K to 2 exists verbatim in `data/standards/ncas-performance-standards.txt`, has no duplicates, and leaves zero K to 2 NCAS Theater performance standards unowned.
- Cross-subject links: `ela:SL.K.6`, `ela:RL.K.3`, `ela:RL.1.3`, and `ela:SL.2.4` all exist in `data/standards/ccss-ela.txt` and match the paired skills.
- Ladder and model continuity: grade K `assumes` fields are all empty; every `assumes`/`hands_on` link across K to 2 and into grade 3 is reciprocal with zero broken IDs; every `model_in` is satisfied by its upstream `model_out`.
- Safety, cultural care, and opt-outs: clear space, no forced roles, watch-first option, voice rest without forced loud sounds, no falls or contact, no hot lights or sharp tools, cultural and sacred-work notes on `story`, and public/story-friend/invented-child opt-outs on `world` and `notice`.
- House style: zero em dashes, zero en dashes, zero standalone "Curio" references, US spelling throughout, and no product or company names.

Not checked:
- Course frame, scope and sequence, unit plans, sections, and days for `theater-grades-k-2` (downstream layers, locked until this progression layer is green).

<!-- read-hashes {"prog:arts-and-music:K-2:th": {"data/progressions/arts.csv#grade=K|1|2&strand=th": "4d173484cd2ccc6a"}} -->
