STATUS: FAIL  
Line: section world-geography-and-ancient-civilizations-ii 8.2

I read the complete section plan, its six pieces, the unit plan, the applicable course rules and ledger rows, and days 92 to 94. The section develops a coherent comparison of deliberative procedures and gives students a meaningful choice of action. Two faults prevent a pass. The printed exit cases do not supply every student with the promised evidence, and the day 95 repair reuses a case already assigned to everyone.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `case-92.md:7–13`, `case-93.md:7–11`, `case-94.md:7–11` | FIRM | content | Each back master contains one case. Each day's print line requires two half slips per sheet. `scripts/lesson.py:2724–2728` duplicates the fronts, while lines 3722–3728 print a blank piece as written. Consequently, 15 duplex sheets supply 30 questions but only 15 case texts. The lower halves lack the evidence required by E92, E93 and E94. This also breaks the independent makeup route in `opener.md:38`. | Give each master two identical half-sheet panels aligned with the two fronts, following `u08-1/case-91.md:11–27`. Include the title and invented-case label in both panels. Specify actual-size duplex printing, long-edge flipping and the cut. Verify both halves separately. |
| `opener.md:40–42` | FIRM | handoff | The day 95 coaching route promises a fresh retry using a proposed bell schedule. `handbacks.csv:173` requires that same fresh retry. However, `u08-3.md:130` already gives everyone a proposed bell schedule and asks whether it establishes acceptance. A student reaching coaching has already answered the proposed retry. This breaks the fresh-case requirement in `lessons.txt` points 46 and 61. | Keep the bell schedule for day 95's opening. Reserve a different coaching case, such as a dated request for additional reading seats with no decision recorded. Ask what happened and whether acceptance or rejection is documented. Update the corresponding handback row and give day 95's writer the distinct retry. |
| `u08-2.md:52,56,75` and `opener.md:18,24` | SOFT | timing | The general pair routine allows one minute each way, while the heading revision gets only the 60 seconds used for totaling. Two full turns would require 120 seconds. The shorter task can fit if its own turn lengths are explicit. | Specify two simultaneous 30-second written turns for the heading revision. Keep the two full one-minute turns for the subsequent deliberation. |
| `u08-2.md:73,128,140` | SOFT | other | The plan still describes the day 91 majority threshold and sections 7.1, 7.2 and 8.1 as planned only, and leaves the extracts pending data entry. The earlier pages now exist, `d091.md:47` teaches the threshold, and the source rows are populated. | Update the dependency and production notes to identify the existing pages and checked extracts. Keep the instruction to supply the majority rule again. |
| `u08-2.md:132` and `work-92.md:9–31` | SOFT | content | The section promises 270 words for sources and work. The day 92 student page and Work 92 total 81 + 222 = 303 words before the slip. The course cap can still be met if the stated oral directions are excluded, but the section's smaller allocation is unclear. | Identify the directions read aloud and give the actual independent reading allocation for day 92, including the silent repair route. Keep the 400-word course limit. |

**Counts:** 2 FIRM, 3 SOFT

**Data fixes for the lead:**

- `handbacks.csv:173`, `94,95,s08-X94 retry,own,5` — replace “a proposed bell schedule versus documented adoption” with “a dated request for additional reading seats with no recorded decision, distinguishing submission from adoption or refusal.” Retain the existing minutes, privacy and return arrangements.
- When day 95 is written, give that separate coaching question its own practice row and matching wrong-answer row. Preserve the bell-schedule opening as a different item.

**For the layer above:** none.

**For the layers below:**

- Apply the corrected two-panel masters to all three daily print routes.
- Preserve the distinct day 95 retry when writing the receiving page.
- Address the day 93 release to partner work identified in the days report.

**Checked / not checked:**

- Read all eleven section fields, all three day blocks, the opener, Class Decision Record, Work 92 and three reserved cases. Checked against `s08.md:20,34,50,62,74–76,83,94–96,131,158–160`, the frame, scope and sequence, defaults, standards parts, materials, errors, handbacks, sources, ledger and relevant item rows.
- Verified the public-comment procedure against the [Town of Erie council guidance](https://erieco.gov/Council) and the voting threshold against the [Erie Home Rule Charter, sections 2.01, 2.02 and 4.02](https://www.erieco.gov/DocumentCenter/View/18769/Home-Rule-Charter). The descriptions of listening, later consideration and majority voting are supported.
- Verified the distinction between authorship, introduction and passage against [Greene Middle School's Student Council constitution](https://greene.pausd.org/school-life/student-council), section 6.1. Verified direct assembly participation against [Athenian Democracy](https://www.worldhistory.org/Athenian_Democracy/).
- The reserved assessment comparison remains distinct from the practice documents and daily cases. The plan preserves student choice, written participation, a classroom alternative, an optional staff route and the day 120 review.
- Both `dayshape.py report` runs returned zero deviations. `frame.py check` returned zero failures.
- The full `lesson.py check` stopped because the sandbox had no usable temporary directory. The read-only, print-disabled `lesson_course.py` check returned zero failures for all six pieces and all three days.
- Checked the print-generation code and source layout. Physical duplex alignment, rendered page counts, handwriting fit and classroom execution were not tested.
- Predicted misconceptions remain the plan's memory-based forecasts. Timing judgments use the written schedules and arithmetic. No external factual finding above rests solely on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-ii:8.2": {"courses/world-geography-and-ancient-civilizations-ii/u08-2/case-92.md": "2f2f5495f136a020", "courses/world-geography-and-ancient-civilizations-ii/u08-2/case-93.md": "b67727f07cdcdebd", "courses/world-geography-and-ancient-civilizations-ii/u08-2/case-94.md": "c00321f9635475cf", "courses/world-geography-and-ancient-civilizations-ii/u08-2/decision.md": "03e1348a436e337f", "courses/world-geography-and-ancient-civilizations-ii/u08-2/opener.md": "41ebc1f8a0844dd0", "courses/world-geography-and-ancient-civilizations-ii/u08-2/work-92.md": "b752adf2fc908521", "docs/courses/world-geography-and-ancient-civilizations-ii/u08-2.md": "0296af3d1940ffc8"}} -->
