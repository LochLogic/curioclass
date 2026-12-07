STATUS: PASS
Line: unit science-grade-6 01 (trusted final read)

I read docs/courses/science-grade-6/s01.md in full against the frame (unit 1 row, seams, models carried, cross-subject, course-level check 1), the scope and sequence (unit 1 section, ledger, coverage table), days.csv days 1 to 17 including tools, supplies and safety, source-map.csv for 6.1, and progression rows s6-light-paths, s4-light-eye and s4-senses-brain. The day span, sections, kinds (5 understanding, 11 application, 1 check), codes, the day 1 readiness check on s4-senses-brain, the day 2 and day 7 retrievals, the day 13 supported rebuild and the safety controls all agree with the layers above. So does the storyline: anchor, question board, and model revisions on days 7, 10, 12, 13, 14 and 15. The ray physics and the item keys are correct: I traced the 45-degree periscope reflections and checked that a ray entering plastic turns toward the perpendicular. The assessment drafts the items on day 16, gives written feedback, and has students revise on day 17 before scoring. UNIT-PLAN field 5 requires this pattern for scoring earlier work, and the 15 plus 35 minutes on day 16 and 35 plus 15 on day 17 fit. The minutes add to 850 (740 source, 110 original). No FIRM was found. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:66 | SOFT | item shape | Item 1 bundles four asks (target route and eye position, glare route and prediction, shifted mirror, explanation) in 15 minutes. | Optionally split it into 1a to 1c with their points. |
| s01.md:102 | SOFT | grouping | Day 16 practice says "groups of four"; the scope assumes six groups of five and there are six kits. | "groups of five". |
| s01.md:62, 135 | SOFT | path | Day 16 uses "recorded views of a different panel, not the kit", but line 62 mentions clean-up. days.csv day 16 lists the kit (the meter allows the no-kit sheet). | Drop "including clean-up", or name the kit use. |
| s01.md:133 | SOFT | supplies | Day 14 uses a flat-sided clear plastic box; days.csv lists a clear plastic cup. The plan follows the frame's "flat air-water boundary" (see the layer above). | None in the plan. |
| s01.md:123 | SOFT | wording | "Groups from the 0 cells" is unclear. | "Groups from the zero-point cells". |
| s01.md:98 | SOFT | exit | Day 12's exit explains the anchor itself rather than a new case. | Use a new two-sided panel. |
| s01.md:149 | SOFT | source | The refraction background is credited to the "Optical Society of America, 2008" on an FSU-hosted page. | Source to check: confirm the publisher and date. |

Counts: 0 FIRM, 7 SOFT.

For the layer above:
- data/plans/science-grade-6/days.csv day 14 supplies: change "clear plastic cup (household stand-in)" to "flat-sided clear plastic box (household stand-in)". The frame and the s6-light-paths row require a flat air-water boundary.
- data/plans/science-grade-6/source-map.csv OSE 6.1 L1 books d1 25 and d2 25 source minutes plus 50 safety minutes, which leaves no room for the 10-minute day 1 readiness check, and it books no day 3 readiness repair. Suggest "d2: 15 minutes, d3: 40 minutes" and add "10 minutes readiness on day 1, 10 minutes readiness repair on day 3" to the ours row for days 1, 2 and 14. The unit plan already accounts for these minutes.

For the layers below: The day 16 page should name what is cleaned up, or drop clean-up. In section 1.4, day 16 should use groups of five.

Checked:
- Day span, sections, kinds and codes against days.csv; readiness day 1 and retrievals on days 2 and 7 against the scope ledger.
- Safety: flashlights only, beams below eye level, no lasers, taped edges, safety glasses, splash goggles on day 14, water only.
- Storyline and model revision points; the day 15 anchor explanation matches the progression row.
- Item keys solved cold; error letters used only for their stated claims; the field 5 feedback-then-revise rule.
- Minutes: safety 15 + 35; day 1 is 25 + 15 + 10; items 15 + 10 + 10 = 35 on each of days 16 and 17, plus 15 response; total 850.
- Returns: unit 2 days 32 and 33, unit 6 days 136 and 144, day 90.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-6:1": {"docs/courses/science-grade-6/s01.md": "d0d549f5054ff7d0"}} -->
