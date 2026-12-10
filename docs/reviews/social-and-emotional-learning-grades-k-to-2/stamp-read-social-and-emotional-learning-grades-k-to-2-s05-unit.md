STATUS: PASS
Line: unit social-and-emotional-learning-grades-k-to-2 5

I read s05.md with its rendered facts, the kindergarten unit 5 frame and scope, all twelve day rows and five retrieval openings, the eight standards entries, the kindergarten progression and its grade 1 handoffs, and the unit-planning and subject guidance. The first draft needed three repairs. The revised plan passes the contributor read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md, counted fields | FIRM | Length | The first draft counted 2,192 words outside the exempt fields and day list. The cap is 1,600. | Trim the standards, carryover, family, sources and preparation prose while retaining the required moves. |
| s05.md, field 5, item 4 | FIRM | Assessment | The first draft asked children to describe taking turns. The kindergarten progression calls for taking turns in one shared build as evidence. | Give each pair four paper tiles and a shared mosaic strip. Keep the sequence of alternating placements as the observable product. |
| s05.md, field 5, day 48 | FIRM | Skill sequence | The first draft put the first unaided rule and bystander moves directly into the observation tasks. | Give a short unaided try on different pictures before collecting the two individual responses. Keep setup, practice, evidence, rule writing, the 12 pair turns and cleanup inside 20 minutes. |

Counts: 3 FIRM fixed, 0 FIRM open, 0 SOFT.

For the layer above: No course-layer change needed. The generated field 4 starter said there was no retrieval task. In days.csv, the `retrieves` column names tasks on days 39, 40, 42, 43 and 46. Correct the generic starter to consider the `retrieves` cells when selecting its field 4 text. The plan follows the ledger.

For the layers below: none.

Checked:

- All 12 generated day rows match the ledger word for word in day, school day, kind, goal, codes and note. The prior unit's close was checked from the day 38 row and unit 4 plan. A finished day 38 Tomorrow line was unavailable.
- The eight begun codes stay at kindergarten depth. Day 48 and 49 rows cover the frame and scope evidence. Correct and missed examples match the look-fors and error letters. The grade 2 library code is a preview at this depth.
- Day 48 uses 2 + 2 + 3 + 1 + 10 + 2 minutes. Day 49 uses 2 + 3 + 12 + 3. All 15 pairs have turns. The 20-minute response is on day 50. Marking takes place outside the student sessions. The six-session short path and the day 44 fold-in keep the assessment evidence.
- Checked invented roles, the health helper wording, disclosures, the movement days and tabletop access, paper records, and the English and Spanish family note. The usual leave-out bridges fit within one ten-minute opening.
- The Ghanaian school account and education manual support the planned Ampe round. Marked spots, low jumps and switching roles after two rounds are classroom choices. The press text was read and the embedded clip was not used. No source is flagged for a browser check. The anticipated errors in field 6 are marked from memory. The pictured materials and specialist sensitivity, safety and Spanish reads are still to come.
- `python -X utf8 scripts/check_safety.py` passed its tool scan. The course-wide unit-plan command returned 1 on the unit 6 starter, and printed PASS for s05.md. The runner owns the full gate.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:

1. Reduced the counted prose to fit the cap.
2. Made item 4 a shared build with a kept sequence of turns.
3. Put separate unaided tries before the day 48 observation and rebalanced the session.

unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:5":{"docs/courses/social-and-emotional-learning-grades-k-to-2/s05.md":"6c726bbdc567e1b2"}} -->
