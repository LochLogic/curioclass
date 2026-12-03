STATUS: PASS
Line: prog arts-and-music K,1,2 da
Read: data/progressions/arts.csv (lines 300-302, 312-314, 324-326, 336-338, 348-350, 360-362, 372-374, 384-386; 24 rows) | All 24 kindergarten through grade 2 Dance rows were checked against `data/standards/ncas-performance-standards.txt`, `data/progressions/physical-education.csv`, `assumes`/`hands_on` handoffs, `model_in`/`model_out` continuity, age-appropriateness, safety and cultural notes, assessability, and AGENTS.md writing rules. All 63 K-2 NCAS Dance standards are uniquely owned, all 3 physical-education cross-subject links (`k-in-place`, `g1-dance-moves`, `g2-dance-sequence`) resolve cleanly, every kindergarten `assumes` cell is empty, every K -> 1 -> 2 -> 3 handoff and model chain is intact, clear-space/watch-first/no-hot-lights safety notes appear in kindergarten, and cultural/sacred teacher notes appear on all six `respond` and `connect` rows.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/progressions/arts.csv:386 | SOFT | Sensitive-ground parity | `da-g2-connect` asks the child to make a dance about something personal and explain how the moves show it without explicitly repeating a public or story-character option marked the same. | Keep a public or story-character option explicit alongside personal topics in the K-2 course frame and unit plans (no progression edit needed). |

Counts: 0 FIRM, 1 SOFT.
Not checked: Grade 3 rows were checked for K-2 handoff targets only. Course frame, scope and sequence, unit plans, sections and days are outside this progression read.

<!-- read-hashes {"prog:arts-and-music:K-2:da": {"data/progressions/arts.csv#grade=K|1|2&strand=da": "328ed40fdc3625ab"}} -->
