STATUS: PASS
Line: prog arts-and-music K,1,2 va
Read: data/progressions/arts.csv (lines 2-4, 14-16, 26-28, 38-40, 50-52, 62-64, 74-76, 86-88; 24 rows) | All 24 kindergarten through grade 2 Visual Arts rows were checked against `data/standards/ncas-performance-standards.txt`, `assumes`/`hands_on` handoffs, `model_in`/`model_out` continuity, age-appropriateness, safety and cultural notes, assessability, and AGENTS.md writing rules. All 45 K-2 NCAS Visual Arts standards are uniquely owned, every kindergarten `assumes` cell is empty, every K -> 1 -> 2 -> 3 handoff and model chain is intact, non-toxic/safe-grip/scissors safety notes appear on `craft`, non-required personal story note appears on `va-k-design`, describe-making-not-grade-picture appears on `va-k-revise`, and cultural/sacred teacher notes appear on `va-g2-museum`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| data/progressions/arts.csv:28 | SOFT | Sensitive-ground parity | `va-g2-design` asks for a picture about an event at home, school or in the neighborhood without repeating the `va-k-design` reminder ("invite stories, never require a private one"). | Keep a public or story-character option explicit alongside home/neighborhood events in the K-2 course frame and unit plans (no progression edit needed). |

Counts: 0 FIRM, 1 SOFT.
Not checked: Grade 3 rows were checked for K-2 handoff targets only. Course frame, scope and sequence, unit plans, sections and days are outside this progression read.

<!-- read-hashes {"prog:arts-and-music:K-2:va": {"data/progressions/arts.csv#grade=K|1|2&strand=va": "eb91dfb985dea8a3"}} -->
