STATUS: PASS
Line: unit english-language-development-grades-3-to-5 6

Read cold: docs/courses/english-language-development-grades-3-to-5/s06.md in full with its facts view (scripts/plan_facts.py), against the frame's unit 6 row, seam rows, cross-subject rows and course-level checks, the scope's unit 6 section and year-end check, days.csv days 96 to 113 (and band day 288, which retrieves g3-sc-argue), progression rows g2-sc-argue, g3-sc-argue and g4-sc-argue, the WIDA words for the three codes, APPROACH.md, the ELD lens and UNIT-PLAN.md rules. The day list matches days.csv word for word; kinds (5, 3, 7, 2, 1), span, weeks 20 to 23, codes, the day 97 retrieval of both rows (2 + 4 + 4 + 2, then 18 minutes), the day 100 SI Explain retrieval through use, the withdrawal days (5 and 6 from day 101, 3 and 4 from day 108, 1 and 2 without the cloze on day 110), the end test (items 1 and 2 on day 111, item 3 on day 112), the respond day and the hand-ons (unit 7 day 115, year-end day 134, grade 4 band day 288) agree with the layers above. The rillshell record and every exit case were rechecked: each key names the right place and counts, no item reuses a worked example's numbers, and each teacher-judged item has look-fors and a seen and not-yet sample at each entry point. Minutes fit (day 111: 2 + 6 + 2 + 18 + 2 = 30, 15 talks; day 112: 2 + 3 + 23 + 2 = 30; day 113: 3 + 20 + 7 = 30; day 105: 15 pairs × 40 seconds = 10 of 12 work minutes). Sensitivity controls (death of organisms told plainly and gently, no comparison with human migration, no personal story, counts-only copy) are present. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:147 | SOFT | family note | The Spanish frame «Creemos que ___» ("We believe that") is not the class frame "Our claim is ___", and blurs the claim-versus-belief contrast of day 108. | Use «Nuestra afirmación es ___. Los datos muestran ___. Otra pista es ___» (confirm in the Spanish read). |
| s06.md:17 | SOFT | time | The shorter path takes "two from the opening routine", which is the whole 2-minute materials step. | Take the two minutes from the guided work block instead. |
| s06.md:151 | SOFT | sources | No explicit "no claim of effect" line in field 10 (the header's "nothing here is built or tried" covers it in part). | Add: "No claim of effect is made." |
| s06.md:135 | SOFT | format | "**Marking.**" follows the list with no blank line, so it renders inside the last bullet. | Insert a blank line before "**Marking.**". |

Counts: 0 FIRM, 4 SOFT.

For the layer above:
- scope-and-sequence.md, grade 3 year map, unit 6 row: "SI.K-3.Explain (owned)" contradicts the frame's unit 6 row ("SI Explain (review; WIDA.ELD-SI.K-3.Explain, owned in unit 4)"). Change to "SI.K-3.Explain (review; owned in unit 4)".
- scope-and-sequence.md, unit 6 Host line: "S.cience grade 3 unit 4" is a typo; change to "Science grade 3 unit 4".
- Generator notes (scripts/unit_skeleton.py / plan_facts.py), not faults in s06.md: the "Time: 30 minutes a day" line prints twice; "Owned codes on no assessment day ... frame Owned standards: WIDA.ELD-SI.K-3.Explain" calls a review id owned, though the frame's unit 6 Owned standards column lists only the two SC ids; the readiness table lists g2-sc-argue only and omits the day 97 retrieval of g3-sc-explain that days.csv names.

For the layers below: none (no section plan file exists for unit 6).

Checked:
- Day list word for word against days.csv; kinds, span, weeks, codes, skills, assess and retrieves columns.
- Frame row, seams (g2-sc-argue to g3-sc-argue to g4-sc-argue), cross-subject rows (host ends school day 98, "just after"), course-level checks; scope unit 6 section.
- Progression rows: entry-point frames, withdrawal rules, forms, words, claim chart model.
- WIDA words for the three codes; both modes of the SC Argue ids assessed.
- Assessment record and all 15 exit cases recomputed against their keys.
- Minutes on days 97, 105, 111, 112, 113 and marking time.
- APPROACH fields 2 to 10, sensitivity and home-language notes, family note in English and Spanish.
- unitplan.py check.

Late leans: none of the listed leans fall in this unit.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:6": {"docs/courses/english-language-development-grades-3-to-5/s06.md": "0b1f5aaf80d4083a"}} -->
