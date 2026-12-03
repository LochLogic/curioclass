STATUS: PASS
Line: prog arts-and-music 9,10,11,12 th
Read: 2026-12-02 by Antigravity (against data/progressions/arts.csv and data/standards/ncas-performance-standards.txt)

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| data/progressions/arts.csv:298 | SOFT | safety | `th-g12-criticism` allows "written or recorded critique" without repeating the recording family-consent and 18+ self-consent note carried on `th-g12-production` (line 297). | Carry the recording consent and 18+ self-consent note into the Theater grades 9 to 12 course frame and unit plans (no change needed to `arts.csv` now). |
| data/progressions/arts.csv:271,287 | SOFT | parity | `th-g9-imagine` (line 271) and `th-g11-imagine` (line 287) do not repeat the Level 1 bridge or Level 3 placement-review note carried on `th-g10-imagine` (line 279). | Keep the full high-school level-placement guidance in the Theater grades 9 to 12 course frame (no change needed to `arts.csv` now). |

Counts: 0 FIRM, 2 SOFT.

Checked:
- All 29 rows in `data/progressions/arts.csv` (lines 271 to 299) covering grades 9, 10, 11, and 12 in strand `th` (8 rows each in grades 9 to 11; 5 capstone rows in grade 12: `concept`, `role`, `production`, `criticism`, `research`).
- Standards coverage: every NCAS Theater code listed in grades 9 to 12 (Proficient, Accomplished, and Advanced HS levels) exists verbatim in `data/standards/ncas-performance-standards.txt`, has no duplicates, and leaves zero high-school NCAS Theater performance standards unowned.
- Ladder and model continuity: every `assumes`/`hands_on` link from grade 8 into grade 9 and across grades 9 to 12 is reciprocal with zero broken IDs; every `model_in` is satisfied by its upstream `model_out`.
- Safety, cultural care, and opt-outs: Level 2 placement review on `th-g10-imagine`; no real weapons, contact stage fights, rehearsed falls, or flames (`th-g9-actor`, `th-g9-design`, `th-g12-role`); seated or supported ensemble versions (`th-g9-show`); public-domain or open-license scripts, no flashing lights, and outside-class consent with 18+ self-consent on `th-g12-production`; cultural and sacred-work notes on `story`, `world`, `th-g10-imagine`, and `th-g12-research`.
- House style: zero em dashes, zero en dashes, zero standalone "Curio" references, US spelling throughout, and no product or company names.

Not checked:
- Course frame, scope and sequence, unit plans, sections, and days for `theater-grades-9-to-12` (downstream layers, locked until this progression layer is green).

<!-- read-hashes {"prog:arts-and-music:9-12:th": {"data/progressions/arts.csv#grade=9|10|11|12&strand=th": "e6246e638fda8d44"}} -->
